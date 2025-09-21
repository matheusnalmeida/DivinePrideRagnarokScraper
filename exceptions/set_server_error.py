class SetServerError(Exception):
    def __init__(self, message="Failed to set server!"):
        self.message = message
        super().__init__(self.message)