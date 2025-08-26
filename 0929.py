class Solution:
    def numUniqueEmails(self, emails: List[str]) -> int:
        unq_mails = set()
        for email in emails:
            local, domain = tuple(email.split("@"))
            local = local.replace(".", "")
            local = local.split("+")[0]
            unq_mails.add(local + "@" + domain)
            
        return len(unq_mails)
            
        
