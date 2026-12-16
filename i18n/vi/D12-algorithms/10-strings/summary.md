---
title: "Tóm tắt"
source: content/D12-algorithms/10-strings/summary.md
source_hash: "4d83e55c"
translator: agent
reviewed_by: ""
---

- Bộ so khớp ngây thơ thử mọi độ dịch và thực hiện nhiều nhất $m(n - m + 1)$ phép so sánh. Trên một văn bản ngẫu nhiên, trung bình nó thực hiện nhiều nhất $\frac{\sigma}{\sigma - 1}(n - m + 1)$ phép so sánh (@alg:str-naive, @prop:str-naive-expected).
- Rabin-Karp so sánh các dấu vân tay modulo một số nguyên tố $q$ và cập nhật chúng trong $O(1)$ bước cho mỗi cửa sổ. Hai từ khác nhau độ dài $m$ va chạm với xác suất nhiều nhất $(m - 1)/q$ với một cơ số ngẫu nhiên (@def:str-fingerprint, @alg:str-rabin-karp, @thm:str-rabin-karp).
- Một biên là một tiền tố thực sự đồng thời là một hậu tố. Các biên của một từ tạo thành chuỗi các biên dài nhất của nó, và hàm tiền tố cho chúng với mọi tiền tố của một mẫu trong $O(m)$ bước (@def:str-border, @prop:str-border-chain, @def:str-prefix-function, @alg:str-prefix-function, @prop:str-prefix-function-linear).
- Knuth-Morris-Pratt đọc mỗi chữ cái của văn bản một lần, đi theo hàm tiền tố khi gặp chỗ không khớp, và thực hiện nhiều nhất $2n$ phép so sánh (@alg:str-kmp, @thm:str-kmp). Hàm tiền tố lưu ôtômat của mẫu trong $O(m)$ bộ nhớ, không cần bảng $(m + 1)\sigma$ phần tử của nó.
- Các chu kỳ của một từ là độ dài của nó trừ đi độ dài các biên của nó. Theo định lý của Fine và Wilf, hai chu kỳ $p$ và $q$ cho chu kỳ $\gcd(p, q)$ khi $n \ge p + q - \gcd(p, q)$, và cận này là chặt (@def:str-period, @prop:str-period-border, @thm:str-fine-wilf).
- Mảng hậu tố liệt kê các hậu tố theo thứ tự đã sắp xếp. Nhân đôi tiền tố với sắp xếp theo cơ số dựng nó trong $O(n \log n)$ bước, và hai phép tìm kiếm nhị phân tìm các lần xuất hiện của một mẫu với $O(m \log n)$ phép so sánh (@def:str-suffix-array, @thm:str-prefix-doubling, @alg:str-suffix-array, @alg:str-sa-search, @prop:str-sa-search).
- Mảng lcp cho từ con lặp lại dài nhất và số $n(n + 1)/2 - \sum_i \mathrm{lcp}[i]$ các từ con phân biệt. Phương pháp của Kasai tính nó trong $O(n)$ bước, vì lcp giảm nhiều nhất 1 từ một vị trí sang vị trí tiếp theo (@def:str-lcp, @thm:str-kasai, @alg:str-kasai, @prop:str-distinct-substrings). Cây hậu tố mang cùng thông tin này.
- Trong Lean, `List.IsPrefix`, `List.IsSuffix` và `List.IsInfix` mô tả các từ con, `List.HasPeriod.gcd` là định lý của Fine và Wilf, và các trường hợp nhỏ được kiểm tra bằng `decide`.
