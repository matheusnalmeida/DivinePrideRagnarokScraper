class Monster:
    def __init__(
            self,
            level, 
            name,
            health, 
            minAttack,
            maxAttack,
            minMagicAttack, 
            maxMagicAttack,
            experience,
            jobExperience,
            race,
            element,
            scale,
            defense,
            magicDefense,
            resistence,
            magicResistence,
            requiredHit,
            requiredFlee,
            type
            ):
        self.level = level
        self.name = name
        self.health = health
        self.minAttack = minAttack
        self.maxAttack = maxAttack
        self.minMagicAttack = minMagicAttack
        self.maxMagicAttack = maxMagicAttack
        self.experience = experience
        self.jobExperience = jobExperience
        self.race = race
        self.element = element                                                        
        self.scale = scale
        self.defense = defense
        self.magicDefense = magicDefense
        self.resistence = resistence                        
        self.magicResistence = magicResistence                        
        self.requiredHit = requiredHit                        
        self.requiredFlee = requiredFlee                        
        self.type = type