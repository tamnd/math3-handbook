---
title: "Những gì đã biết"
source: content/D15-randomized-algorithms/07-dimension-reduction-nns/08-dimr-known.md
source_hash: "3f3d798e"
translator: agent
reviewed_by: ""
---

Mục này phát biểu các kết quả mà không chứng minh. Mỗi kết quả lấy từ bài báo được trích dẫn cùng với nó.

Việc tính $f(x) = Gx/\sqrt k$ tốn $kd$ bước, và với $\varepsilon$ nhỏ thì $k = \lceil 4 \ln n/D \rceil$ vào khoảng $8\varepsilon^{-2} \ln n$. Ailon và Chazelle đã làm cho ánh xạ này nhanh [@ailon2009]. Phép biến đổi Johnson-Lindenstrauss nhanh của họ là $\Phi = PHD$, một tích của ba ma trận ngẫu nhiên. Ở đây $D$ là ma trận đường chéo có các dấu ngẫu nhiên, $H$ là ma trận Walsh-Hadamard, và $P$ là một ma trận thưa ngẫu nhiên cỡ $k \times d$. Tích $HD$ trải đều mỗi vectơ, để ma trận thưa $P$ có thể lấy mẫu vectơ đó, và $Hy$ tốn $O(d \log d)$ bước nhờ phép biến đổi nhanh. Với $p = 1, 2$, họ ánh xạ vào $\mathbb{R}^k$ với chuẩn $\ell_p$ trong thời gian
$$ O\bigl(d \log d + \min\{d \varepsilon^{-2} \log n,
    \ \varepsilon^{p-4} \log^{p+1} n\}\bigr) . $$

Số hàng không thể nhỏ hơn nhiều. Johnson và Lindenstrauss đã chỉ ra rằng có những tập gồm $n$ điểm cần $\Omega(\log n)$ chiều khi $\varepsilon < \frac12$, như Larsen và Nelson kể lại [@larsen2017]. Cận tốt nhất cho mọi ánh xạ khi đó là $\Omega(\varepsilon^{-2} \log n/\log(1/\varepsilon))$, của Welch, Levenshtein và Alon. @exr:dimr-simplex-lower chứng minh một dạng yếu hơn: $k = \Omega(\log n)$ với mỗi $\varepsilon \le 1/6$ cố định. Hằng số của nó phụ thuộc vào $\varepsilon$, nên nó không cho $\Omega(\varepsilon^{-2} \log n)$ đều theo $\varepsilon$. Larsen và Nelson đã lấp khoảng trống này [@larsen2017]. Với mọi $n, d \ge 2$ và $1/\min\{n, d\}^{0.4999} < \varepsilon < 1$, có một tập gồm $n$ điểm của $\mathbb{R}^d$ cần $k = \Omega(\varepsilon^{-2} \log n)$ với mọi ánh xạ $f$ thỏa mãn @eq:dimr-jl, dù tuyến tính hay không. Vậy, tính đến ngày 2026-12-29, cận $k = O(\varepsilon^{-2} \log n)$ của @thm:dimr-jl là tối ưu với khoảng giá trị này của $\varepsilon$, sai khác một thừa số hằng.

Với khoảng cách Euclid, Datar, Immorlica, Indyk và Mirrokni băm bằng $h(v) = \lfloor (\langle a, v \rangle + b)/w \rfloor$, trong đó $a$ có các phần tử chuẩn tắc độc lập, $b$ có phân phối đều trên $[0, w]$, và $w > 0$ cố định [@dataretal2004]. Hai điểm xung đột khi hình chiếu của chúng trên đường thẳng của $a$ rơi vào cùng một đoạn có độ dài $w$. Bằng tính toán số, họ thấy rằng số mũ nhỏ hơn $1/c$ với $1 < c \le 10$. Andoni và Indyk đạt được $\rho = 1/c^2 + O(\log \log n/\log^{1/3} n)$ bằng cách chiếu vào một không gian có số chiều thấp và cắt không gian đó bằng các quả cầu ngẫu nhiên [@andoniindyk2008]. Với $c = 2$, số mũ dần tới $\frac14$ cho khoảng cách Euclid. Với khoảng cách Hamming, phép lấy mẫu bit cho nhiều nhất là $\frac12$, và theo các cận dưới nêu ở đoạn sau, không có họ nào làm tốt hơn nhiều.

Với một bán kính $r$ phù hợp, các cận dưới đúng cho mọi họ nhạy địa phương. Motwani, Naor và Panigrahy đã chỉ ra $\rho \ge (e^{1/c} - 1)/(e^{1/c} + 1) \ge 0.46/c$ trong không gian Hamming, sai khác một số hạng dần tới $0$, như O'Donnell, Wu và Zhou kể lại [@odonnellwuzhou2014]. O'Donnell, Wu và Zhou đã cải thiện cận này thành $\rho \ge 1/c - o_d(1)$, nếu $p_2$ không nhỏ theo hàm mũ của $d$ [@odonnellwuzhou2014]. Cận của họ cho $1/c^2$ với khoảng cách Euclid và $1/c$ với khoảng cách Jaccard $1 - J$. Các cận này khớp với các số mũ của phép lấy mẫu bit, của họ của Andoni và Indyk, và của MinHash (@exr:dimr-minhash-rho). Vậy, tính đến ngày 2026-12-29, ba họ này là tối ưu trong số các họ nhạy địa phương không phụ thuộc dữ liệu, sai khác các số hạng dần tới $0$. Ở đây, không phụ thuộc dữ liệu nghĩa là họ được cố định trước khi biết các điểm của $P$. Tính đến ngày 2026-12-29, phép băm phụ thuộc dữ liệu làm tốt hơn. Andoni và Razenshteyn chọn các hàm băm sau khi xem $P$. Họ đạt được số mũ $1/(2c^2 - 1)$ cho khoảng cách Euclid và $1/(2c - 1)$ cho khoảng cách Hamming, sai khác một số hạng dần tới $0$ [@andonirazenshteyn2015].

Các chứng minh của chương này chặn trực tiếp các đuôi của một tổng các bình phương độc lập. Sự tập trung của độ đo cho một cái nhìn rộng hơn: trong một tích của nhiều không gian xác suất, hầu hết mọi điểm đều nằm gần mỗi tập có xác suất $\frac12$. D4 chứng minh một dạng của điều này, bất đẳng thức Talagrand (@thm:expo-talagrand), với khoảng cách lồi $d_T$. Tập P8 Xác suất nhiều chiều bàn về chủ đề này một cách đầy đủ.

## Chương này dẫn tới đâu

Chương sau trở lại bổ đề địa phương của D4. Ở đó, bổ đề chỉ chứng minh rằng có một đối tượng tốt; chương sau tìm ra một đối tượng như vậy bằng một thuật toán rút lại các biến của các biến cố xấu.

::: check chk:dimr-known

1. Với $c = 2$, hãy so sánh $n^\rho$ với $n = 10^6$ khi $\rho = \frac12$ và khi $\rho = \frac14$.
2. Cận của Larsen và Nelson có cho phép một ánh xạ phi tuyến dùng ít hàng hơn @thm:dimr-jl, sai khác một thừa số hằng, không?
:::
