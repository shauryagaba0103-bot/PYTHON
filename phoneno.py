import phonenumbers
from phonenumbers import carrier, geocoder, timezone


def check_number(raw_number: str, default_region: str = "IN") -> None:
    try:
        num = phonenumbers.parse(raw_number, default_region)
    except phonenumbers.NumberParseException as e:
        print(f"{raw_number} -> Invalid format ({e})")
        return

    possible = phonenumbers.is_possible_number(num)
    valid = phonenumbers.is_valid_number(num)
    region = geocoder.description_for_number(num, "en") or "Unknown"
    operator = carrier.name_for_number(num, "en") or "Unknown/VoIP/Unassigned"
    zones = timezone.time_zones_for_number(num)

    # Quick heuristic for obvious dummy/repeated digits
    digits = "".join(ch for ch in raw_number if ch.isdigit())
    looks_fake = len(set(digits)) <= 2 or digits.endswith(("000000", "123456"))

    print(f"Number:   {phonenumbers.format_number(num, phonenumbers.PhoneNumberFormat.INTERNATIONAL)}")
    print(f"Possible: {possible} | Valid: {valid}")
    print(f"Region:   {region}")
    print(f"Carrier:  {operator}")
    print(f"Timezone: {', '.join(zones) if zones else 'Unknown'}")
    if not valid or looks_fake:
        print("Flag:     Likely fake, unassigned, or test number")


if __name__ == "__main__":
    user_num = input("Enter phone number (e.g. +919876543210): ").strip()
    check_number(user_num, default_region="IN")
