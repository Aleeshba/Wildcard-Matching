#include <iostream>
#include <vector>
#include <string>
using namespace std;

// Backtracking
bool backtrack(const string &text, const string &pattern, int i, int j){// text = Hello World, pattern = *llo?W*, 11, pattern.length() = 7
    // i is the current index in text. j is the current index in pattern.
    if (j == pattern.length()) // BASE CASE
        return i == text.length(); // If j has reached the end of pattern, check if i has also reached the end of text. If both i and j are at the end, the function returns true (a complete match). If j is at the end, but i is not, return false (no match
    if (pattern[j] == '*') // If pattern[j] is *, there are two recursive calls
    // backtrack(text, pattern, i, j + 1): Treat * as matching zero characters (skip it)
    // backtrack(text, pattern, i + 1, j): Treat * as matching one or more characters (advance i).
        return backtrack(text, pattern, i, j + 1) || (i < text.length() && backtrack(text, pattern, i + 1, j));
    else // When pattern[j] is not *
    // If pattern[j] matches text[i] (or if pattern[j] is ?), the function calls backtrack for the next characters (i + 1 and j + 1). If there’s no match, it returns false
        return i < text.length() && (pattern[j] == text[i] || pattern[j] == '?') && backtrack(text, pattern, i + 1, j + 1);
}  

bool isMatchBacktrack(const string &text, const string &pattern) {
    return backtrack(text, pattern, 0, 0); // The primary function isMatchBacktrack initializes the recursive backtrack function with indices i = 0 and j = 0 for text and pattern
}

// Dynamic Programming
bool isMatchDP(const string &text, const string &pattern) { // text = Hello World, pattern = *llo?W*
    int n = text.length(), m = pattern.length();            // n = 11, m = 7
    vector<vector<bool>> dp(n + 1, vector<bool>(m + 1, false));
    dp[0][0] = true;   // Empty pattern matches an empty text
    for (int j = 1; j <= m; j++) { // Handles cases where the pattern has leading(starting) * characters, which can match an empty text
        if (pattern[j - 1] == '*')
            dp[0][j] = dp[0][j - 1];
    }
    for (int i = 1; i <= n; i++) {
        for (int j = 1; j <= m; j++) {
            if (pattern[j - 1] == '?' || pattern[j - 1] == text[i - 1]) {
                dp[i][j] = dp[i - 1][j - 1];
            } else if (pattern[j - 1] == '*') {
                dp[i][j] = (dp[i - 1][j] || dp[i][j - 1]);  // dp[i-1][j]: Treats * as matching one or more characters (move in text).
                                                            // dp[i][j-1]: Treats * as matching zero characters (skip *).
            }
        }
    }
    return dp[n][m]; // Represents whether the entire text matches the entire pattern
}

// NFA
bool wild_nfa(const string &text, const string &pattern) { // text = Hello World, pattern = *llo?W*
    // int i, nmatch = 0;                                  // n = 11, m = 7
    string star;               // Hold a substring of pattern after *
    vector<string> match;      // Pattern strings being actively matched. It starts with the initial pattern.
    match.push_back(pattern);
    for (int s = 0; s < text.length(); s++) {
        if (!star.empty() && (star[0] == text[s] || star[0] == '?')) { // s = 2, 3 
            // If star has a value (indicating a substring starting after *), and text[s] matches the first character of star (or if star[0] is ?), then star is added to match. This supports handling any text sequence that follows the *
            cout << "Star: " << star << ", s = " << s << ", First condition: " << (star[0] == text[s]) << ", Second condition: " << (star[0] == '?') << endl;
            match.push_back(star);
        }
        for (int i = 0; i < match.size(); i++) {
            string p = match[i];   // For each active pattern in match, it takes p as the current pattern segment to process.
            cout << "i = " << i << ", p = " << p << ", match size = " << match.size() << endl;
            if (p[0] == '*') {  // If the first character of p is *, it means the current part of the pattern can match any number of characters.
                while (p[0] == '*') {
                    p = p.substr(1); // The while loop removes all consecutive * characters at the beginning of p, making p the part of the pattern after the *
                }
                star = p; // star is then set to the remaining pattern after the *, which will be used to match characters after the *
                if (star.empty()) {
                    return true; // If star is now empty, it means * can match all remaining characters in text, so the function returns true
                }
                match.clear(); // The match list is cleared since this new star pattern will be the focus.
                s--; // s-- is used to reprocess the same text character in the next iteration with the new star
                break;
            }
            if (p[0] == text[s] || p[0] == '?') {
                match[i] = p.substr(1);  // If the current character in p matches text[s] (or p[0] is ?), then p advances by one character (removing p[0])
            } else {
                auto a = match.begin() + i;
                match.erase(a); // If p[0] does not match text[s], p is removed from match since it no longer matches text
                i--;
            }
        }
    }
    for (int i = 0; i < match.size(); i++) {
        string p = match[i];  // After exiting the main loop, the function checks if any remaining patterns in match can match by clearing leading * characters in each. If a pattern becomes empty, it indicates that all characters were matched successfully, so the function returns true
        while (!p.empty() && p[0] == '*') {
            p = p.substr(1);
        }
        if (p.empty()) {
            return true;
        }
    }
    return false;
}

// Greedy Iterative
bool wild_match_iter(const string &text, const string &pattern) { // Hello World, *llo?W?d, text.size() = 11, pattern.size() = 8
                                                                  // 012345678910 01234567 
    int t = 0, p = 0; // t is a pointer for text, and p is a pointer for pattern.                                            
    int locp = -1;    // Stores the most recent location in pattern where * was found
    int loct = -1;    // Stores the position in text to resume matching after the *
    while (t < text.size()) {
        if (p < pattern.size() && pattern[p] == '*') { // If pattern[p] is *
            locp = ++p;        // locp = p = 1   // locp is set to the position just after *
            loct = t;          // loct = 0       // loct is set to t. This effectively saves the state to backtrack if needed
            if (p == pattern.size()) { // If p has reached the end of pattern, the function returns true because * can match any remaining characters in text
                return true;
            }
            continue;
        }
        if (p >= pattern.size() || (pattern[p] != text[t] && pattern[p] != '?')) {  //If p is out of bounds or if text[t] does not match pattern[p] (and pattern[p] is not ?), it means a mismatch.
            if (locp == -1) {  // If there’s no * to backtrack to (i.e., locp == -1), the function returns false
                return false;
            } 
            // If there was a *, the function backtracks: t is incremented from the saved position locs, and p resets to locp, trying to find a match.
            t = ++loct;      // loct = t = 2 
            p = locp;        // p = 1        
            continue;
        }
        p++, t++; // If pattern[p] matches text[t] or if pattern[p] is ?, both pointers p and s increment by 1    p = 7, t = 8
    }
    while (p < pattern.size() && pattern[p] == '*') {
        p++; // any trailing * in pattern are skipped since they can match zero characters
    }
    return p == pattern.size(); // p is at the end(true) or not(false)
}

// Main function
int main() {
    string text = "hello";
    string pattern = "he*o";
    // string pattern = "*llo?W?d";

    // Backtracking
    // cout << "Backtracking" << endl;
    // isMatchBacktrack(text, pattern) ? cout << "true\n\n" : cout << "false\n\n";

    // Dynamic Programming
    // cout << "Dynamic Programming" << endl;
    // isMatchDP(text, pattern) ? cout << "true\n\n" : cout << "false\n\n";

    // NFA
    // cout << "NFA" << endl;
    wild_nfa(text, pattern) ? cout << "true\n\n" : cout << "false\n\n";

    // Iterative
    // cout << "Iterative" << endl;
    // wild_match_iter(text, pattern) ? cout << "true\n\n" : cout << "false\n\n";

    return 0;
}

