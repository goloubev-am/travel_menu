def generate_recommendations(interview_data):
    recommendations = []
    
    # Базовые рекомендации на основе destination
    destination = interview_data.get('destination', '').lower()
    travel_type = interview_data.get('travel_type', '')
    duration = interview_data.get('duration', '')
    budget = interview_data.get('budget', '')
    season = interview_data.get('season', '')
    activities = interview_data.get('activities', [])
    special_needs = interview_data.get('special_needs', [])
    
    # Рекомендации для разных типов путешествий
    if travel_type == 'beach':
        recommendations.extend([
            {
                'category': 'Защита от солнца',
                'product': 'Водостойкий солнцезащитный крем SPF 50+',
                'description': 'Высококачественный крем для защиты от UV лучей',
                'reason': 'Необходим для пляжного отдыха',
                'priority': 1
            },
            {
                'category': 'Пляжный аксессуар',
                'product': 'Надувной матрас для плавания',
                'description': 'Легкий и компактный матрас',
                'reason': 'Для комфортного отдыха на воде',
                'priority': 2
            }
        ])
    
    elif travel_type == 'mountain':
        recommendations.extend([
            {
                'category': 'Экипировка',
                'product': 'Треккинговые палки',
                'description': 'Складные палки для горных походов',
                'reason': 'Облегчают подъем в горы',
                'priority': 1
            },
            {
                'category': 'Одежда',
                'product': 'Термобелье',
                'description': 'Теплое нижнее белье для активного отдыха',
                'reason': 'Защита от холода в горах',
                'priority': 1
            }
        ])
    
    # Рекомендации по сезону
    if season == 'winter':
        recommendations.extend([
            {
                'category': 'Одежда',
                'product': 'Термос для горячих напитков',
                'description': 'Сохраняет тепло до 12 часов',
                'reason': 'Для согрева в холодную погоду',
                'priority': 2
            }
        ])
    
    elif season == 'summer':
        recommendations.extend([
            {
                'category': 'Гигиена',
                'product': 'Спрей от насекомых',
                'description': 'Защита от комаров и клещей',
                'reason': 'Актуально для летнего сезона',
                'priority': 2
            }
        ])
    
    # Рекомендации по активности
    if 'hiking' in activities:
        recommendations.extend([
            {
                'category': 'Обувь',
                'product': 'Треккинговые ботинки',
                'description': 'Водонепроницаемые ботинки для походов',
                'reason': 'Для пеших прогулок по пересеченной местности',
                'priority': 1
            }
        ])
    
    if 'photography' in activities:
        recommendations.extend([
            {
                'category': 'Электроника',
                'product': 'Портативный штатив',
                'description': 'Легкий компактный штатив для фотоаппарата',
                'reason': 'Для качественной съемки во время путешествий',
                'priority': 2
            }
        ])
    
    # Рекомендации по особым потребностям
    if 'family' in special_needs:
        recommendations.extend([
            {
                'category': 'Для детей',
                'product': 'Дорожная аптечка для детей',
                'description': 'Специальная аптечка с детскими лекарствами',
                'reason': 'Для безопасности детей во время путешествия',
                'priority': 1
            }
        ])
    
    if 'health' in special_needs:
        recommendations.extend([
            {
                'category': 'Здоровье',
                'product': 'Дорожная аптечка расширенная',
                'description': 'Комплекс медицинских средств для путешествий',
                'reason': 'Для решения возможных проблем со здоровьем',
                'priority': 1
            }
        ])
    
    # Уникализируем рекомендации
    unique_recommendations = []
    seen_products = set()
    
    for rec in recommendations:
        if rec['product'] not in seen_products:
            unique_recommendations.append(rec)
            seen_products.add(rec['product'])
    
    return unique_recommendations