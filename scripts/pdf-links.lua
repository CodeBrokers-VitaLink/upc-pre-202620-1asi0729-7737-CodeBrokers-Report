-- Keep repository-relative Markdown links navigable inside the compiled PDF.
local targets = {}

function Pandoc(doc)
  doc:walk({Header = function(header)
    local filename = header.identifier:match('([^/]+%.md)__')
    if filename then
      -- file-scope separates path components with double underscores.
      filename = filename:match('([^_]+%.md)$') or filename
      if not targets[filename] then targets[filename] = header.identifier end
      if pandoc.utils.stringify(header.content):match('^3%.1%.') then
        targets['31-user-stories.md'] = header.identifier
      end
    end
  end})
  return doc:walk({Link = function(link)
    if link.target:match('^%a[%w+.-]*:') then return nil end
    local filename = link.target:match('([^/]+%.md)$')
    if filename then
      local destination = targets[filename]
      if not destination then error('Missing PDF destination: ' .. link.target) end
      link.target = '#' .. destination
      return link
    end
  end})
end
