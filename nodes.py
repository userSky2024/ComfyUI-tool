from inspect import cleandoc
from datetime import datetime

class CurrentDate:
    """
    输出当前日期字符串
    """
    def __init__(self):
        pass

    @classmethod
    def INPUT_TYPES(s):
        """
            返回包含所有输入字段配置的字典。
            
            Returns: `dict`:
                - Key input_fields_group (`string`): required, hidden 或 optional
                - Value input_fields (`dict`): 输入字段配置
        """
        return {
            "required": {
                "date_format": ("STRING", {
                    "multiline": False,
                    "default": "%Y-%m-%d",
                    "tooltip": "日期格式字符串，例如: %Y-%m-%d %H:%M:%S"
                }),
            }
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("date_string",)
    DESCRIPTION = cleandoc(__doc__)
    FUNCTION = "get_current_date"
    OUTPUT_NODE = False
    OUTPUT_TOOLTIPS = ("当前日期字符串",)
    CATEGORY = "Utils/Date"

    def get_current_date(self, date_format):
        """
            获取当前日期字符串。
            
            Args:
                date_format (str): 日期格式字符串
                
            Returns:
                tuple: 包含日期字符串的元组
        """
        current_date = datetime.now().strftime(date_format)
        return (current_date,)

    @classmethod
    def IS_CHANGED(s, date_format):
        """
            每次调用都返回不同的值，使节点每次都重新执行。
        """
        return datetime.now().timestamp()


# 导出节点字典
NODE_CLASS_MAPPINGS = {
    "CurrentDate": CurrentDate
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "CurrentDate": "当前日期"
}
