# Book Review API

A robust RESTful API built with Django and Django REST Framework (DRF) that allows users to browse books, write reviews, and manage accounts securely using JSON Web Tokens (JWT).

## 🚀 Features & Permissions Matrix

| Endpoint | Method | Description | Permission Requirement |
| :--- | :--- | :--- | :--- |
| `/api/register/` | POST | Register a new user | Anyone |
| `/api/token/` | POST | Login & obtain JWT | Anyone |
| `/api/token/refresh/` | POST | Refresh an expired access token | Anyone |
| `/api/change-password/` | POST | Change account password | Authenticated User |
| `/api/books/` | GET | List all books | Anyone |
| `/api/books/` | POST | Create a new book entry | Admin Users Only |
| `/api/books/<id>/` | GET | Retrieve book & inline reviews | Anyone |
| `/api/books/<id>/` | PUT/DELETE| Update or Delete a book entry | Admin Users Only |
| `/api/books/<id>/reviews/`| GET | Get all reviews for a book | Anyone |
| `/api/books/<id>/reviews/`| POST | Add a review to a book | Authenticated User |
| `/api/reviews/<id>/` | PUT/DELETE| Update or Delete a review | Review Owner Only |

---

## 🛠️ Local Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone <your-github-repo-url>
   cd book_review_api