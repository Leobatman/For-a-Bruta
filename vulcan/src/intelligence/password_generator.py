"""
Enterprise Password Generator and Profiling Tools
"""
import itertools
import string
import logging
from typing import List, Optional, Set
from pydantic import BaseModel, Field

logger = logging.getLogger(__name__)

class GeneratorRules(BaseModel):
    """Configuration model for password generation rules."""
    min_length: int = Field(default=8, ge=1)
    max_length: int = Field(default=16, le=128)
    use_lowercase: bool = True
    use_uppercase: bool = True
    use_digits: bool = True
    use_special: bool = True
    custom_charset: Optional[str] = None
    common_bases: List[str] = Field(default_factory=lambda: ["admin", "root", "sys", "test", "demo"])
    max_results: int = Field(default=1_000_000, le=10_000_000)

class TargetProfile(BaseModel):
    """Model representing targeted entity details for spear-phishing/profiling."""
    names: List[str] = Field(default_factory=list)
    dates_of_birth: List[str] = Field(default_factory=list) # Formats: YYYY, MMDDYYYY, etc.
    company_names: List[str] = Field(default_factory=list)
    keywords: List[str] = Field(default_factory=list)
    years_range: List[int] = Field(default_factory=lambda: list(range(2020, 2026)))

class PasswordGenerator:
    """
    Enterprise-grade Password Generator for dictionary building and target profiling.
    Supports permutations, leet-speak translation, and mask-based generation.
    """
    
    LEET_MAP = {
        'a': ['4', '@'],
        'e': ['3'],
        'i': ['1', '!'],
        'o': ['0'],
        's': ['5', '$'],
        't': ['7']
    }

    @classmethod
    def _build_charset(cls, rules: GeneratorRules) -> str:
        if rules.custom_charset:
            return rules.custom_charset
            
        charset = ''
        if rules.use_lowercase:
            charset += string.ascii_lowercase
        if rules.use_uppercase:
            charset += string.ascii_uppercase
        if rules.use_digits:
            charset += string.digits
        if rules.use_special:
            charset += '!@#$%^&*()_+-=[]{}|;:,.<>?'
        return charset

    @classmethod
    def generate_mutations(cls, base_word: str) -> Set[str]:
        """Generates advanced mutations for a single base word."""
        mutations = set()
        
        # Case permutations
        mutations.add(base_word)
        mutations.add(base_word.lower())
        mutations.add(base_word.upper())
        mutations.add(base_word.capitalize())
        
        # Suffix/Prefix combinations
        common_suffixes = ['123', '!', '1234', '2023', '2024', '1']
        for suffix in common_suffixes:
            mutations.add(f"{base_word}{suffix}")
            mutations.add(f"{base_word.capitalize()}{suffix}")
            mutations.add(f"{suffix}{base_word}")
        
        # Leet-speak generator (simple substitution)
        leet_word = base_word.lower()
        for char, replacements in cls.LEET_MAP.items():
            if char in leet_word:
                for rep in replacements:
                    mutations.add(leet_word.replace(char, rep))
                    mutations.add(base_word.capitalize().replace(char, rep))
                    
        return mutations

    @classmethod
    def generate_brute_force_list(cls, rules: Optional[GeneratorRules] = None) -> List[str]:
        """Generates a raw combinatoric brute-force wordlist."""
        rules = rules or GeneratorRules()
        charset = cls._build_charset(rules)
        
        if not charset:
            raise ValueError("Charset is empty based on provided rules.")
            
        wordlist: List[str] = []
        
        logger.info(f"Generating brute-force list for length {rules.min_length}-{rules.max_length}")
        
        for length in range(rules.min_length, rules.max_length + 1):
            for combination in itertools.product(charset, repeat=length):
                wordlist.append(''.join(combination))
                if len(wordlist) >= rules.max_results:
                    logger.warning("Max results reached for brute force generator.")
                    return wordlist
                    
        return wordlist

    @classmethod
    def build_targeted_dictionary(cls, profile: TargetProfile) -> List[str]:
        """
        Builds a highly targeted wordlist using advanced profiling (OSINT data).
        Applies combinatorics between names, dates, and companies.
        """
        base_words = set(profile.names + profile.company_names + profile.keywords)
        raw_words = set()
        
        # Combine base words with years
        for word in base_words:
            raw_words.add(word)
            for year in profile.years_range:
                raw_words.add(f"{word}{year}")
                raw_words.add(f"{word}_{year}")
                
        # Combine with dates of birth
        for word in base_words:
            for dob in profile.dates_of_birth:
                raw_words.add(f"{word}{dob}")
                raw_words.add(f"{dob}{word}")
                
        # Apply mutations to all discovered base forms
        final_dictionary = set()
        for word in raw_words:
            final_dictionary.update(cls.generate_mutations(word))
            
        logger.info(f"Generated {len(final_dictionary)} targeted passwords.")
        return list(final_dictionary)
