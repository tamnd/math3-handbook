---
title: "Chương trình ngắn nhất trong F5"
source: content/P5-information-theory/06-universal-coding/08-lziv-link-kolmogorov.md
source_hash: "6baeb80f"
translator: agent
reviewed_by: ""
---

## Độ dài trung bình của chương trình ngắn nhất {#sec:lziv-link-shortest-program link=F5}

F5 đo một xâu $x$ mà không cần phân phối nào. Số $C(x)$ của F5 là độ dài của đầu vào ngắn nhất mà với nó một máy vạn năng cố định viết ra $x$. Theo @thm:kolm-invariance của F5, không máy nào khác tốt hơn quá một hằng số $c_M$, và hằng số này không phụ thuộc vào $x$. Đây là một mã phổ dụng hoàn hảo với một khuyết điểm: F5 chứng minh rằng không chương trình nào tính được $C(x)$. So với các mã của chương này thì nó thế nào?

Cho $X_1, X_2, \ldots$ là các lần tung một đồng xu có xác suất $\theta$. Ta chỉ ra rằng $\frac1n \, \mathbb{E} \, C(X^n) \to h(\theta)$.

*Cận trên.* Gọi $M$ là máy đọc $E(n)$, sau đó đọc từ mã số học cho ước lượng của @sec:lziv-kt, rồi viết ra văn bản. Mọi số trong máy này đều là phân số, nên $M$ tồn tại, và máy này không chứa $\theta$. Theo @thm:lziv-kt, số bit trung bình mà máy đọc không vượt quá $n h(\theta) + \frac12 \log n + 3$ cộng với độ dài của $E(n)$. Định lý bất biến cộng thêm $c_M$.

*Cận dưới.* Với mỗi văn bản $x^n$, lấy đầu vào ngắn nhất $p$ của nó, và đặt $E(\lvert p \rvert + 1)$ trước $p$. Các văn bản khác nhau có các đầu vào khác nhau, nên các từ này lập thành một mã tiền tố. Theo @thm:srcd-entropy-bound, độ dài trung bình của mã này ít nhất bằng $H(X^n) = n h(\theta)$. Một đầu vào không bao giờ dài hơn $n$ cộng với một hằng số, theo @prop:kolm-upper của F5. Vậy các từ $E(\lvert p \rvert + 1)$ thêm nhiều nhất khoảng $\log n + 2 \log \log n$ bit.

Vậy với các đồng xu, entropy là độ dài trung bình của chương trình ngắn nhất tính trên mỗi chữ cái, sai khác các số hạng có cỡ $\frac{\log n}n$. Cùng chứng minh này dùng được cho các xích, nhờ @prop:lziv-contexts. Với một văn bản riêng lẻ, $C(x)$ có thể nhỏ hơn rất nhiều so với mọi chi phí của chương này. Một chương trình ngắn viết ra các số nhị phân từ 1 đến 65535 liền nhau. Trong @sec:lziv-parsing, mã Lempel-Ziv làm cho văn bản này dài thêm.
