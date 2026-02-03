class FileSystem:
    def __init__(self):
        # Root is always a directory
        self.root = {'type': 'dir', 'children': {}}

    def _parse_path(self, path):
        """/a/b//c -> ['a', 'b', 'c']"""
        return [p for p in path.strip("/").split("/") if p]

    def _traverse(self, parts, mkdirs=False):
        """Walk the tree and return the node."""
        curr = self.root
        for part in parts:
            # Step 1: stop if path crosses a file
            if curr['type'] == 'file':
                return None
            
            # Step 2: create missing directories if requested
            if part not in curr['children']:
                if mkdirs:
                    curr['children'][part] = {'type': 'dir', 'children': {}}
                else:
                    return None
            
            # Step 3: move down one level
            curr = curr['children'][part]

        return curr

    def create_file(self, path, content):
        # Step 1: split path into folders + filename
        folders = self._parse_path(path)
        filename = folders.pop(-1)

        # Step 2: get parent directory (create if missing)
        parent = self._traverse(folders, mkdirs=True)
        
        # Step 3: create or overwrite file
        parent['children'][filename] = {'type': 'file', 'content': content}

    def read_file(self, path):
        # Step 1: traverse to the node
        parts = self._parse_path(path)
        node = self._traverse(parts)
        
        # Step 2: return content for file nodes
        if node and node['type'] == 'file':
            return node['content']

        # Step 3: missing or directory -> None
        return None

    def ls(self, path):
        # Step 1: traverse to the node
        parts = self._parse_path(path)
        node = self._traverse(parts)
        
        # Step 2: missing path -> empty
        if not node:
            return []

        # Step 3: file path -> return its name
        if node['type'] == 'file':
            return [parts[-1]] 

        # Step 4: directory -> return sorted children
        return sorted(list(node['children'].keys()))

    def mkdir(self, path):
        # Step 1: parse and traverse with mkdirs=True
        parts = self._parse_path(path)
        self._traverse(parts, mkdirs=True)

    def move(self, source, dest):
        # Step 1: parse source/dest
        src_parts = self._parse_path(source)
        dest_parts = self._parse_path(dest)

        # Step 2: get source node and parent
        src_name = src_parts[-1]
        src_parent = self._traverse(src_parts[:-1])
        if not src_parent or src_name not in src_parent['children']:
            return  # Source does not exist
        
        src_node = src_parent['children'][src_name]

        # Step 3: check destination
        dest_node = self._traverse(dest_parts)
        
        if dest_node and dest_node['type'] == 'dir':
            # Step 4a: move inside existing directory
            dest_node['children'][src_name] = src_node
            del src_parent['children'][src_name]
        else:
            # Step 4b: rename into dest path
            dest_name = dest_parts[-1]
            dest_parent = self._traverse(dest_parts[:-1])
            
            if dest_parent:
                dest_parent['children'][dest_name] = src_node
                del src_parent['children'][src_name]

    def find(self, path, pattern):
        # Step 1: traverse to start node
        results = []
        parts = self._parse_path(path)
        start_node = self._traverse(parts)
        
        # Step 2: missing path -> empty
        if not start_node:
            return []

        # Step 3: define simple pattern matcher
        def match(name, pat):
            if pat == name: return True
            if pat.startswith("*") and name.endswith(pat[1:]): return True
            if pat.endswith("*") and name.startswith(pat[:-1]): return True
            return False

        # Step 4: DFS to collect matches
        def dfs(node, current_path_parts):
            name = current_path_parts[-1] if current_path_parts else ""
            
            if current_path_parts and match(name, pattern):
                full_path = "/" + "/".join(current_path_parts)
                results.append(full_path)

            if node['type'] == 'dir':
                for child_name, child_node in node['children'].items():
                    dfs(child_node, current_path_parts + [child_name])

        if start_node['type'] == 'file':
            # Step 5: file root -> return only if it matches
            if match(parts[-1] if parts else "", pattern):
                return ["/" + "/".join(parts)] if parts else []
            return []

        # Step 6: start DFS from children inside path
        for child_name, child_node in start_node['children'].items():
            dfs(child_node, parts + [child_name])
        
        # Step 7: return sorted results
        return sorted(results)