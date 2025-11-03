class LinkRepository:
    __init__():
        self.users = [
                        {'user_id': 1, 'username': 'Dolan', 'is_super_user': True},
                        {'user_id': 2, 'username': 'Gooby', 'is_super_user': False}
        ]
        self.urls = [
                {'url_id': 1, 'user_id': 1, 'url': 'http://github.com', 'title': 'Github', 'last_accessed': '2024-12-01T10:02:22.568024', 'created_at': '2024-12-01T10:02:22.568024', 'updated_at': '2024-12-01T10:02:22.568024'},
                {'url_id': 2, 'user_id': 2, 'url': 'http://pornhub.com', 'title': 'Pornhub', 'last_accessed': '2024-12-05T10:02:22.568024', 'created_at': '2024-12-05T10:02:22.568024', 'updated_at': '2024-12-05T10:02:22.568024'}
        ]
        self.tags = [
                { 'tag_id': 1, 'tag_name': 'car' },
                { 'tag_id': 2, 'tag_name': 'Clarabelle' },
                { 'tag_id': 3, 'tag_name': 'how_to_cheat' }
        ]
        self.url_tags = [
                { 'url_id': 1, 'tag_id': 2 },
                { 'url_id': 1, 'tag_id': 3 },
                { 'url_id': 2, 'tag_id': 1 },
                { 'url_id': 2, 'tag_id': 2 }
        ]

    
    def search_links(self):
        pass
    def get_link_by_id(self):
        pass
    def create_link(self):
        pass
    def update_link(self):
        pass
    def delete_link(self):
        pass

    def _read_users(self):
        return self.users

    def _read_user(self, user_id: str):
        return next((u for u in self.users if u['user_id'] == user_id), None)
    
    def _read_urls(self):
        return self.urls
    
    def _read_url(self, url_id: int):
        return next((u for u in self.urls if u['url_id'] == url_id), None)
    
    def _read_tags(self):
        return self.tags

    def _read_tag(self, tag_id: int):
        return next((t for t in self.tags if t['tag_id'] == tag_id), None)

