-- Format only tables explicitly marked for the Sprint collaboration layout.
function Div(div)
  if not FORMAT:match('latex') or not div.classes:includes('sprint-collaboration') then
    return nil
  end

  local widths = {0.12, 0.20, 0.23, 0.20, 0.11, 0.14}
  local formatted = div:walk({Table = function(tbl)
    if #tbl.colspecs ~= #widths then
      error('Sprint collaboration table must have six columns')
    end
    for index, width in ipairs(widths) do
      tbl.colspecs[index] = {pandoc.AlignLeft, width}
    end
    return tbl:walk({Code = function(code)
      if code.text:match('^feature/') then
        return pandoc.RawInline('latex', '\\nolinkurl{' .. code.text .. '}')
      end
    end})
  end})

  local blocks = pandoc.List({pandoc.RawBlock('latex', [[
\begin{landscape}
\begingroup
\footnotesize
\setlength{\tabcolsep}{4pt}
\renewcommand{\arraystretch}{1.15}
]])})
  blocks:extend(formatted.content)
  blocks:insert(pandoc.RawBlock('latex', '\\endgroup\n\\end{landscape}'))
  return blocks
end
