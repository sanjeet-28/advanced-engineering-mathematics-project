-- Automatic per-section EXAMPLE numbering filter for Quarto
-- Resets example counter at each level-1 or numbered level-2 section heading.
-- Formats matching level >= 3 headings as "EXAMPLE <n>: <Title>" and marks them .unnumbered
-- while preserving all identifiers and TOC entries.

local function stringify_inlines(inlines)
  return pandoc.utils.stringify(inlines)
end

local function is_example_header(el)
  if el.level < 3 then
    return false
  end
  local id = el.identifier or ""
  if id:match("^exm%-") or id:match("^ex%-") then
    return true
  end
  local txt = stringify_inlines(el.content)
  if txt:match("^%s*[Ee][Xx][Aa][Mm][Pp][Ll][Ee]%s+%d+") or txt:match("^%s*[Ee][Xx][Aa][Mm][Pp][Ll][Ee]%s*[:.]") or txt:match("^%s*[Ee][Xx][Aa][Mm][Pp][Ll][Ee]%s+") or txt:match("^%s*[Ee][Xx][Aa][Mm][Pp][Ll][Ee]$") then
    return true
  end
  return false
end

local function strip_example_prefix(inlines)
  -- Convert inlines to a copy and strip leading "EXAMPLE [N][:.] "
  local out = pandoc.List()
  local stripped = false
  local i = 1
  while i <= #inlines do
    local el = inlines[i]
    if not stripped then
      if el.t == "Str" then
        local t = el.text
        if t:match("^[Ee][Xx][Aa][Mm][Pp][Ll][Ee]$") then
          -- skip "EXAMPLE" and optional following space + number + colon/dot + space
          i = i + 1
          while i <= #inlines and inlines[i].t == "Space" do
            i = i + 1
          end
          if i <= #inlines and inlines[i].t == "Str" and inlines[i].text:match("^%d+[:.]?$") then
            i = i + 1
            while i <= #inlines and inlines[i].t == "Space" do
              i = i + 1
            end
          elseif i <= #inlines and inlines[i].t == "Str" and inlines[i].text:match("^[:.]$") then
            i = i + 1
            while i <= #inlines and inlines[i].t == "Space" do
              i = i + 1
            end
          end
          stripped = true
        elseif t:match("^[Ee][Xx][Aa][Mm][Pp][Ll][Ee][:.]$") then
          i = i + 1
          while i <= #inlines and inlines[i].t == "Space" do
            i = i + 1
          end
          stripped = true
        else
          stripped = true
          out:insert(el)
          i = i + 1
        end
      elseif el.t == "Space" then
        i = i + 1
      else
        stripped = true
        out:insert(el)
        i = i + 1
      end
    else
      out:insert(el)
      i = i + 1
    end
  end
  return out
end

function Pandoc(doc)
  local ex_count = 0
  for i, blk in ipairs(doc.blocks) do
    if blk.t == "Header" then
      if blk.level == 1 then
        ex_count = 0
      elseif blk.level == 2 then
        -- Reset on every numbered section (and also on section-level headings)
        ex_count = 0
      elseif is_example_header(blk) then
        ex_count = ex_count + 1
        local rest = strip_example_prefix(blk.content)
        local new_content = pandoc.List({
          pandoc.Str("EXAMPLE"),
          pandoc.Space(),
          pandoc.Str(tostring(ex_count) .. ( (#rest > 0) and ":" or "" ))
        })
        if #rest > 0 then
          new_content:insert(pandoc.Space())
          for _, item in ipairs(rest) do
            new_content:insert(item)
          end
        end
        blk.content = new_content
        if not blk.classes:includes("unnumbered") then
          blk.classes:insert("unnumbered")
        end
        doc.blocks[i] = blk
      end
    end
  end
  return doc
end
