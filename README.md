# 📝 BlogPost

A Django-based Blog Management System that provides APIs for creating, reading, updating, and deleting blog posts.  
Built using the Django REST Framework (DRF), it supports filtering, searching, and ordering of posts — making it efficient and developer-friendly.

---

## 🔑 Features

- 🧱 CRUD APIs for managing blog posts and authors  
- 🔍 Filtering on all model fields (`filterset_fields = '__all__'`)  
- 🧭 Search functionality (e.g., search blog by title or author)  
- 📊 Ordering results on any field (e.g., date, title, etc.)  
- 🧩 Structured Django app with `models`, `serializers`, `views`, and `urls`  
- ⚡ Built using Django REST Framework with `DjangoFilterBackend`, `SearchFilter`, and `OrderingFilter`

---

## ⚙️ Tech Stack

| Component | Technology |
|------------|-------------|
| **Backend** | Django, Django REST Framework |
| **Database** | SQLite |
| **Filtering/Search** | django-filter |
| **Environment** | Python 3.x, pip, venv |

---

📈 Performance Highlights

🔎 SearchFilter — search by blog title or author name

🎯 OrderingFilter — order by published date or title

⚙️ DjangoFilterBackend — filter by multiple model fields

🧱 Lightweight and modular architecture for easy scalability
________________________________________________________________________________________________________________

🔥 Contribution

Contributions are welcome! 🚀
If you’d like to add features such as authentication, tagging feel free to fork and improve.