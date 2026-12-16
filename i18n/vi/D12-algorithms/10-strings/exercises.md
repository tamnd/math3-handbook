---
title: "Bài tập"
source: content/D12-algorithms/10-strings/exercises.md
source_hash: "56d26184"
translator: agent
reviewed_by: ""
---

::: exercise exr:str-pi-hand {level=1}
Tính hàm tiền tố của $p = \text{abcabdabcabc}$ bằng @alg:str-prefix-function. Sau đó chạy @alg:str-kmp cho mẫu này trên văn bản abcabdabcabdabcabc. Cho các lần xuất hiện và số phép so sánh.
:::

::: exercise exr:str-sa-hand {level=1}
Liệt kê các hậu tố của abracadabra theo thứ tự đã sắp xếp. Cho mảng hậu tố, mảng lcp và từ con lặp lại dài nhất. Từ này có bao nhiêu từ con khác rỗng phân biệt?
:::

::: exercise exr:str-rk-hand {level=1}
Chạy @alg:str-rabin-karp trong cơ số 10 modulo 7 trên dãy chữ số 14142135623730 với mẫu 35. Liệt kê dấu vân tay của mỗi cửa sổ, và đánh dấu các lần xuất hiện và các lần khớp giả.
:::

::: exercise exr:str-shortest-border {level=2}
Cho $w$ là một từ có độ dài $n$ có một biên khác rỗng, và cho $u$ là biên khác rỗng ngắn nhất của nó. Chứng minh rằng $u$ không có biên khác rỗng nào, và $2|u| \le n$. Cho một từ có $2|u| = n$.
:::

::: exercise exr:str-pi-changes {level=2}
Cho $\pi$ là hàm tiền tố của một mẫu có độ dài $m$. Chứng minh rằng $\pi(q + 1) \le \pi(q) + 1$, và tổng các lượng giảm $\pi(q) - \pi(q + 1) > 0$ nhỏ hơn $m$. Suy ra rằng $\sum_{q=1}^{m-1} |\pi(q + 1) - \pi(q)| < 2m$.
:::

::: exercise exr:str-all-periods {level=2}
(a) Tìm mọi chu kỳ của abaabaab. (b) Cho $r$ là chu kỳ nhỏ nhất của một từ $w$ có độ dài $n$. Chứng minh rằng $w = u^k$ với một từ $u$ và một $k \ge 2$ nào đó khi và chỉ khi $r < n$ và $r$ chia hết $n$. (c) Hai lần xuất hiện của $p$ trong một văn bản bắt đầu tại các độ dịch $s < s'$ với $s' - s < |p|$. Chứng minh rằng $p$ có chu kỳ $s' - s$. (d) Cho $p$ có chu kỳ nhỏ nhất $r$. Chứng minh bằng @thm:str-fine-wilf rằng hai lần xuất hiện của $p$ với $s' - s \le |p| - r$ cách nhau một khoảng là bội của $r$.
:::

::: exercise exr:str-wildcard {level=2}
Một mẫu có thể chứa ký hiệu ?, ký hiệu này khớp với mọi chữ cái. (a) Với một mẫu $p = p' \, ? \, p''$ có một dấu ?, tìm mọi lần xuất hiện trong một văn bản có độ dài $n$ trong $O(n + m)$ bước bằng @alg:str-kmp. (b) Với số dấu ? bất kỳ, điều chỉnh các dấu vân tay của @def:str-fingerprint: bỏ các vị trí của ? ra khỏi tổng. Chứng minh rằng các cửa sổ vẫn có thể được cập nhật trong $O(1)$ bước mỗi cửa sổ nếu mẫu có một số cố định dấu ?.
:::

::: exercise exr:str-distinct-abab {level=2}
Tính mảng hậu tố và mảng lcp của abab. Dùng @prop:str-distinct-substrings để đếm các từ con khác rỗng phân biệt của nó, và liệt kê chúng để kiểm tra số đếm.
:::

::: exercise exr:str-fine-wilf-sharp {level=3}
(a) Chứng minh dạng yếu hơn của @thm:str-fine-wilf với $n \ge p + q$ thay cho $n \ge p + q - \gcd(p, q)$, bằng cách chứng minh rằng chính $w$ có chu kỳ $p - q$ khi $q < p$. (b) Cho $q \ge 2$ và $p = q + 1$. Chứng minh rằng $a^{q-1} b \, a^{q-1}$ có các chu kỳ $p$ và $q$ và độ dài $p + q - \gcd(p, q) - 1$, nhưng không có chu kỳ 1. Vậy cận của định lý là chặt với các cặp này.
:::

::: exercise exr:str-lcp-range {level=3}
Cho $\mathrm{lcp}$ là mảng lcp của $s$, và cho $i < j$. Chứng minh rằng
$$ \operatorname{lcp}\bigl(s[\mathrm{sa}[i]:], s[\mathrm{sa}[j]:]\bigr) = \min\{\mathrm{lcp}[i + 1], \dots, \mathrm{lcp}[j]\} . $$
Dùng điều này để tìm từ con dài nhất xuất hiện ít nhất $k$ lần trong $s$ trong $O(nk)$ bước, khi biết $\mathrm{sa}$ và $\mathrm{lcp}$.
:::

::: exercise exr:str-rk-false {level=3}
(a) Lấy các chữ cái $a = 0$ và $b = 1$, số nguyên tố $q = 11$ và $m = 3$. Tìm mọi cơ số $b$ mà với nó baa và aab có cùng dấu vân tay. Kết luận rằng cận $(m - 1)/q$ của @thm:str-rabin-karp đạt được. (b) Chứng minh rằng với $q > n m^2$, số phép so sánh kỳ vọng của @alg:str-rabin-karp nhỏ hơn $mk + 1$, trong đó $k$ là số lần xuất hiện. (c) Dạng Monte Carlo báo mỗi cửa sổ có dấu vân tay khớp. Chặn xác suất để đầu ra của nó sai.
:::

::: exercise exr:str-min-rotation {level=3}
Các phép quay của một từ $w$ có độ dài $n$ là các từ $w[i:] \, w[0:i]$. Chứng minh rằng chúng là các từ con có độ dài $n$ của $ww$. Tìm phép quay nhỏ nhất theo thứ tự từ điển trong $O(n \log n)$ bước bằng mảng hậu tố của $ww$. Booth tìm ra một phương pháp trong $O(n)$ bước dựa trên hàm tiền tố [@booth1980].
:::

::: exercise exr:str-common-substring {level=3}
Cho $x$ và $y$ là các từ, và cho $\#$ là một chữ cái không có trong cả hai. Chứng minh rằng từ con chung dài nhất của $x$ và $y$ có độ dài $\max \mathrm{lcp}[i]$ trên một số cặp hậu tố đứng cạnh nhau trong mảng hậu tố của $x\#y$. Đó là các cặp đứng cạnh nhau mà một hậu tố bắt đầu trong $x$ và hậu tố kia trong $y$. Suy ra một thuật toán trong $O((|x| + |y|) \log(|x| + |y|))$ bước.
:::

::: exercise exr:str-kmp-paper {level=4 source=knuthmorrispratt1977}
Knuth, Morris và Pratt [@knuthmorrispratt1977] nghiên cứu số liên kết mà bộ so khớp có thể đi theo tại một chữ cái của văn bản. Đọc phân tích của họ, và kiểm tra nó trên các từ Fibonacci cho bởi $f_1 = \text{b}$, $f_2 = \text{a}$ và $f_k = f_{k-1} f_{k-2}$. So sánh cận này với $2n$ phép so sánh của @thm:str-kmp.
:::

::: exercise exr:str-fine-wilf-paper {level=4 source=fine1965}
Fine và Wilf [@fine1965] phát biểu định lý của họ cho hai dãy tuần hoàn trùng nhau trên một đoạn các số hạng liên tiếp. Chứng minh rằng dạng của họ và @thm:str-fine-wilf suy ra nhau. Sau đó đọc phiên bản của họ cho các hàm của một biến thực, và so sánh nó với phiên bản cho dãy.
:::

::: exercise exr:str-manber-paper {level=4 source=manber1993}
Manber và Myers [@manber1993] tìm kiếm trong một mảng hậu tố trong $O(m + \log n)$ bước. Đọc cách họ dùng lcp của mẫu với hai đầu của khoảng tìm kiếm. Giải thích tại sao một phép so sánh ở giữa khoảng có thể bỏ qua các chữ cái mà cả hai đầu đã có chung với mẫu.
:::

::: exercise exr:str-kasai-paper {level=4 source=kasai2001}
Kasai và các cộng sự [@kasai2001] dùng mảng lcp để mô phỏng một lần duyệt cây hậu tố từ các lá lên. Đọc phương pháp của họ, và dùng nó để tìm, với mỗi độ dài $\ell$, số từ con phân biệt có độ dài $\ell$ xuất hiện ít nhất hai lần.
:::

::: exercise exr:str-karp-rabin-paper {level=4 source=karp1987}
Karp và Rabin [@karp1987] cố định cơ số và chọn số nguyên tố một cách ngẫu nhiên. Đọc cận của họ cho xác suất của một lần khớp giả, cận này đếm các ước nguyên tố của một số. So sánh nó với @thm:str-rabin-karp, trong đó số nguyên tố cố định và cơ số là ngẫu nhiên.
:::

::: exercise exr:str-doubling-compute {level=2 compute=true}
Dựng mảng hậu tố của một văn bản ngẫu nhiên có $10^6$ chữ cái trên $\{a, b, c, d\}$ theo ba cách: bằng `SuffixArray`, bằng `sort.Slice` trên các hậu tố, và bằng `suffixarray.New` từ thư viện chuẩn của Go. Đo thời gian của ba phương pháp, và đếm số vòng nhân đôi. Lặp lại với văn bản $a^{10^6}$, và giải thích sự thay đổi.
:::
