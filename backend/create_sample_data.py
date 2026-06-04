"""
Sample data creation script
Run: python manage.py shell < create_sample_data.py
Or: python manage.py shell
     >>> exec(open('create_sample_data.py').read())
"""

from apps.categories.models import Category
from apps.movies.models import Movie
from django.contrib.auth.models import User

print("Creating sample data...")

# Create superuser if not exists
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
    print("✓ Superuser created (username: admin, password: admin123)")

# Create categories
categories_data = [
    {
        'name': 'Sci-Fi',
        'slug': 'sci-fi',
        'description': 'Science Fiction movies exploring future technology, space, and alternate realities'
    },
    {
        'name': 'Action',
        'slug': 'action',
        'description': 'High-energy action movies with thrilling sequences and stunts'
    },
    {
        'name': 'Drama',
        'slug': 'drama',
        'description': 'Dramatic films focusing on character development and emotional themes'
    },
    {
        'name': 'Comedy',
        'slug': 'comedy',
        'description': 'Funny movies designed to entertain and make you laugh'
    },
    {
        'name': 'Thriller',
        'slug': 'thriller',
        'description': 'Suspenseful movies that keep you on the edge of your seat'
    },
]

for cat_data in categories_data:
    category, created = Category.objects.get_or_create(
        slug=cat_data['slug'],
        defaults=cat_data
    )
    if created:
        print(f"✓ Category created: {category.name}")

# Create movies
movies_data = [
    {
        'category': 'sci-fi',
        'title': 'Interstellar',
        'year': 2014,
        'director': 'Christopher Nolan',
        'rating': 8.7,
        'duration': 169,
        'country': 'USA',
        'poster_url': 'https://image.tmdb.org/t/p/w500/gEU2QniE6E77NI6lCU6MxlNBvIx.jpg',
        'description': 'A team of explorers travel through a wormhole in space in an attempt to ensure humanity\'s survival.',
        'highlight': 'Mind-bending sci-fi masterpiece about love, time, and the survival of humanity'
    },
    {
        'category': 'sci-fi',
        'title': 'The Matrix',
        'year': 1999,
        'director': 'The Wachowskis',
        'rating': 8.7,
        'duration': 136,
        'country': 'USA',
        'poster_url': 'https://image.tmdb.org/t/p/w500/f89U3ADr1oiB1s9GkdPOEpXUk5H.jpg',
        'description': 'A computer hacker learns from mysterious rebels about the true nature of his reality and his role in the war against its controllers.',
        'highlight': 'Revolutionary visual effects and philosophical depth that redefined sci-fi cinema'
    },
    {
        'category': 'sci-fi',
        'title': 'Inception',
        'year': 2010,
        'director': 'Christopher Nolan',
        'rating': 8.8,
        'duration': 148,
        'country': 'USA',
        'poster_url': 'https://image.tmdb.org/t/p/w500/9gk7adHYeDvHkCSEqAvQNLV5Uge.jpg',
        'description': 'A thief who steals corporate secrets through the use of dream-sharing technology is given the inverse task of planting an idea.',
        'highlight': 'Complex narrative about dreams within dreams with stunning visuals'
    },
    {
        'category': 'action',
        'title': 'The Dark Knight',
        'year': 2008,
        'director': 'Christopher Nolan',
        'rating': 9.0,
        'duration': 152,
        'country': 'USA',
        'poster_url': 'https://image.tmdb.org/t/p/w500/qJ2tW6WMUDux911r6m7haRef0WH.jpg',
        'description': 'When the menace known as the Joker wreaks havoc and chaos on the people of Gotham, Batman must accept one of the greatest psychological tests.',
        'highlight': 'Heath Ledger\'s legendary performance as the Joker in this dark superhero epic'
    },
    {
        'category': 'action',
        'title': 'Mad Max: Fury Road',
        'year': 2015,
        'director': 'George Miller',
        'rating': 8.1,
        'duration': 120,
        'country': 'Australia',
        'poster_url': 'https://image.tmdb.org/t/p/w500/hA2ple9q4qnwxp3hKVNhroipsir.jpg',
        'description': 'In a post-apocalyptic wasteland, a woman rebels against a tyrannical ruler in search for her homeland.',
        'highlight': 'Non-stop action masterpiece with incredible practical effects and stunts'
    },
    {
        'category': 'drama',
        'title': 'The Shawshank Redemption',
        'year': 1994,
        'director': 'Frank Darabont',
        'rating': 9.3,
        'duration': 142,
        'country': 'USA',
        'poster_url': 'https://image.tmdb.org/t/p/w500/q6y0Go1tsGEsmtFryDOJo3dEmqu.jpg',
        'description': 'Two imprisoned men bond over a number of years, finding solace and eventual redemption through acts of common decency.',
        'highlight': 'Timeless tale of hope, friendship, and perseverance in the face of injustice'
    },
    {
        'category': 'drama',
        'title': 'Forrest Gump',
        'year': 1994,
        'director': 'Robert Zemeckis',
        'rating': 8.8,
        'duration': 142,
        'country': 'USA',
        'poster_url': 'https://image.tmdb.org/t/p/w500/arw2vcBveWOVZr6pxd9XTd1TdQa.jpg',
        'description': 'The presidencies of Kennedy and Johnson, the Vietnam War, and other historical events unfold from the perspective of an Alabama man.',
        'highlight': 'Heartwarming story spanning decades of American history through one man\'s eyes'
    },
    {
        'category': 'comedy',
        'title': 'The Grand Budapest Hotel',
        'year': 2014,
        'director': 'Wes Anderson',
        'rating': 8.1,
        'duration': 99,
        'country': 'USA',
        'poster_url': 'https://image.tmdb.org/t/p/w500/eWdyYQreja6JGCzqHWXpWHDrrPo.jpg',
        'description': 'A writer encounters the owner of an aging high-class hotel, who tells him of his early years serving as a lobby boy.',
        'highlight': 'Visually stunning comedy with Wes Anderson\'s signature quirky style'
    },
    {
        'category': 'thriller',
        'title': 'Se7en',
        'year': 1995,
        'director': 'David Fincher',
        'rating': 8.6,
        'duration': 127,
        'country': 'USA',
        'poster_url': 'https://image.tmdb.org/t/p/w500/6yoghtyTpznpBik8EngEmJskVUO.jpg',
        'description': 'Two detectives hunt a serial killer who uses the seven deadly sins as his motives.',
        'highlight': 'Dark and twisted thriller with an unforgettable ending'
    },
    {
        'category': 'thriller',
        'title': 'Fight Club',
        'year': 1999,
        'director': 'David Fincher',
        'rating': 8.8,
        'duration': 139,
        'country': 'USA',
        'poster_url': 'https://image.tmdb.org/t/p/w500/pB8BM7pdSp6B6Ih7QZ4DrQ3PmJK.jpg',
        'description': 'An insomniac office worker and a devil-may-care soapmaker form an underground fight club that evolves into something much more.',
        'highlight': 'Cult classic with mind-blowing twist and social commentary'
    },
]

for movie_data in movies_data:
    category_slug = movie_data.pop('category')
    category = Category.objects.get(slug=category_slug)
    
    movie, created = Movie.objects.get_or_create(
        title=movie_data['title'],
        year=movie_data['year'],
        defaults={**movie_data, 'category': category}
    )
    if created:
        print(f"✓ Movie created: {movie.title} ({movie.year})")

print("\n✅ Sample data creation completed!")
print("\nYou can now:")
print("1. Login to admin panel: http://localhost:8000/admin/")
print("   Username: admin")
print("   Password: admin123")
print("\n2. Test the API endpoints:")
print("   - POST /api/auth/register/")
print("   - POST /api/auth/login/")
print("   - GET /api/categories/")
print("   - GET /api/movies/")
print("   - GET /api/movies/?category=sci-fi")
print("   - GET /api/movies/?search=matrix")
print("   - GET /api/movies/?ordering=-rating")
