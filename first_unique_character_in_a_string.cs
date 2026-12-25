

public int FirstUniqChar(string s)
{
    var count = new int[26];
    foreach (var c in s) count[c - 'a']++;
    for (int i = 0; i < s.Length; i++)
        if (count[s[i] - 'a'] == 1) return i;
    return -1;
}