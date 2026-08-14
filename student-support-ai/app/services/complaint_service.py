from typing import Dict, Any

class ComplaintService:
    def classify_complaint(self, description: str) -> Dict[str, Any]:
        """Classifies support issue into Category, Subcategory, and Priority."""
        lower = description.lower()
        
        category = "General Support"
        subcategory = "Miscellaneous"
        priority = "Medium"
        
        if any(k in lower for k in ["hostel", "room", "fan", "ac", "light", "water", "plumbing", "bed"]):
            category = "Hostel & Facilities"
            if any(k in lower for k in ["fan", "light", "ac", "switch", "power"]):
                subcategory = "Electrical"
                priority = "High" if "ac" in lower or "power" in lower else "Medium"
            elif any(k in lower for k in ["water", "pipe", "leak", "tap", "bathroom"]):
                subcategory = "Plumbing"
                priority = "High"
            else:
                subcategory = "Infrastructure"
                
        elif any(k in lower for k in ["fee", "payment", "portal", "receipt", "challan", "dues"]):
            category = "Finance & Accounts"
            subcategory = "Fee Gateway"
            priority = "High"
            
        elif any(k in lower for k in ["wifi", "internet", "login", "password", "email", "portal", "lms"]):
            category = "IT Support"
            subcategory = "Network & Portal"
            priority = "High" if "login" in lower or "wifi" in lower else "Medium"
            
        elif any(k in lower for k in ["marks", "attendance", "exam", "grade", "syllabus"]):
            category = "Academics"
            subcategory = "Examination & Grades"
            priority = "Medium"

        return {
            "category": category,
            "subcategory": subcategory,
            "priority": priority,
            "suggested_action": f"Forwarded to {category} department desk for priority resolution."
        }

complaint_service = ComplaintService()
