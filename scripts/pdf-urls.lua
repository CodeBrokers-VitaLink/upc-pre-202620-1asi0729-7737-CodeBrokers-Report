-- Print complete URLs as copyable text, with line breaks inside the margins.
function Div(div)
  if FORMAT:match('latex') and div.classes:includes('url-entry') then
    local blocks = pandoc.List({pandoc.RawBlock('latex', '\\noindent\\begin{minipage}{\\linewidth}')})
    blocks:extend(div.content)
    blocks:insert(pandoc.RawBlock('latex', '\\end{minipage}\\par\\medskip'))
    return blocks
  end
end

function CodeBlock(block)
  if FORMAT:match('latex') and block.classes:includes('copyable-url') then
    if not block.text:match('^https?://') or block.text:find('[{}\n\r]') then
      error('copyable-url must contain one complete HTTP(S) URL')
    end
    return pandoc.RawBlock('latex', '\\begingroup\n\\small\n\\urlstyle{tt}\n' ..
      '\\noindent\\nolinkurl{' .. block.text .. '}\\par\n\\endgroup')
  end
end
