from collections.abc import Mapping
from typing import Any

from rule_builder.rules import Has, Rule
from worlds.AutoWorld import World

from . import items, locations, regions, web_world
from . import options as smb_options  

class BananaManiaWorld(World):
    """
    Super Monkey Ball Banana Mania is a Super Monkey Ball game that brings together the
    classic levels from Super Monkey Ball 1 and 2, with remastered graphics and new modes.
    """

    game = "Super Monkey Ball Banana Mania"

    web = web_world.BananaManiaWebWorld()

    options_dataclass = smb_options.BananaManiaOptions
    options: smb_options.BananaManiaOptions

    location_name_to_id = locations.get_location_names_with_ids()
    item_name_to_id = items.ITEM_NAME_TO_ID

    item_name_groups = items.ITEM_GROUPS

    origin_region_name = "Menu"

    ut_can_gen_without_yaml = True

    def custom_ut_sort(self, region_label: str, location_label: str) -> str | int:
        
        sorting_key: str | int = self.location_name_to_id[location_label]
        return sorting_key

    def generate_early(self) -> None:

        challenges_enabled = 0
        for opt in [self.options.smb1_casual, self.options.smb1_normal, self.options.smb1_expert, self.options.smb1_master,
                    self.options.smb2_casual, self.options.smb2_normal, self.options.smb2_expert, self.options.smb2_master]:
            if opt:
                challenges_enabled += 1

        if challenges_enabled < self.options.goal_challenge_modes.value:
            self.options.goal_challenge_modes.value = challenges_enabled

        passthrough = getattr(self.multiworld, "re_gen_passthrough", {})
        if self.game in passthrough:
            for key, value in passthrough[self.game].items():
                if hasattr(self.options, key):
                    getattr(self.options, key).value = value

    def create_regions(self) -> None:
        regions.create_and_connect_regions(self)
        locations.create_all_locations(self)

    def create_items(self) -> None:
        items.create_all_items(self)

    def create_item(self, name: str) -> items.BananaManiaItem:
        return items.create_item_with_correct_classification(self, name)
    
    def get_filler_item_name(self) -> str:
        return items.get_random_filler_item_name(self)

    def fill_slot_data(self) -> Mapping[str, Any]:
        return self.options.as_dict(
            "goal_worlds", "goal_challenge_modes",
            "banana_missions", "time_missions", "extra_goals", "nonstop_missions", "world_structure",
            "logic_difficulty", "smb1_casual", "smb1_normal", "smb1_expert", "smb1_master", 
            "smb2_casual", "smb2_normal", "smb2_expert", "smb2_master", "deluxe_stages",
            "deluxe_unlock_style", "reverse_mode", "dark_banana_mode", "golden_banana_mode", "original_stages_mode" 
        )

    @staticmethod
    def interpret_slot_data(slot_data: dict[str, Any]) -> dict[str, Any]:
        return slot_data
