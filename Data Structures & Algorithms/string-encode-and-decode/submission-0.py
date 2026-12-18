class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for word in strs:
            encoded_string += f"{len(word)}#{word}"
        return encoded_string
    def decode(self, s: str) -> List[str]:
        decoded_list = []
        point = 0
        while point < len(s):
            word_length = ""
            decoded_string = ""
            while s[point] != "#":
                word_length += s[point]
                point += 1
            length = int(word_length)
            point += 1
            decoded_string = s[point:point+length]
            point += length
            decoded_list.append(decoded_string)
        return decoded_list
        # return decoded_list
