---
title: "Khai triển tiệm cận và bổ đề Watson"
source: content/N23-special-functions-asymptotics-approximation/05-asymptotic-expansions/index.md
source_hash: "cdec8d6a"
translator: agent
reviewed_by: ""
---

Chuỗi $1 - x + 2x^2 - 6x^3 + 24x^4 - \cdots$ với các số hạng $(-1)^n n! \, x^n$ không hội tụ với bất kỳ $x \ne 0$ nào. Dù vậy, chuỗi này vẫn tính được một hàm. Tại $x = 0.1$, tổng của chín số hạng đầu tiên là $0.91582$, còn tích phân
$$ S(x) = \int_0^\infty \frac{e^{-t}}{1 + xt} \, dt $$
có giá trị $0.91563$ tại đó. @fig:asxp-euler cho thấy hàm $S$ và bốn tổng riêng. Mỗi tổng riêng đều tốt ở gần 0 và kém đi khi ra xa 0. Lấy nhiều số hạng hơn chỉ tốt hơn trên một khoảng ngắn hơn.

::: figure fig:asxp-euler {fig=n23-asxp-euler width=0.85}
Hàm $S(x)$ trên $[0, 0.5]$ (nét đậm), và các tổng gồm 2, 3, 6 và 9 số hạng đầu tiên của chuỗi $1 - x + 2x^2 - 6x^3 + \cdots$ của hàm này. Một đường thẳng đứng nét đứt đánh dấu $x = 0.1$. Các tổng có 6 và 9 số hạng ra khỏi hình tại $x = 0.35$ và $x = 0.25$.
:::

Một chuỗi thuộc loại này là một khai triển tiệm cận. Khai triển này cho biết một hàm có dáng điệu thế nào ở gần một điểm hoặc ở gần vô cùng, và không khẳng định rằng các số hạng của nó có tổng. Chương này cho khái niệm ấy một ý nghĩa chính xác, và nói rõ những phép toán nào của đại số và giải tích là được phép. Mọi dãy số đều là dãy hệ số của một khai triển như vậy, dù dãy tăng nhanh đến đâu.

Phần lớn các khai triển sinh ra từ tích phân và từ phương trình vi phân. Bổ đề Watson biến một chuỗi tại $t = 0$ thành một khai triển của $\int_0^\infty e^{-zt} f(t) \, dt$ khi $z \to \infty$, mỗi số hạng chỉ cần một dòng. Một định lý thứ hai tìm các nghiệm của $w'' = q w$ ở vô cùng từ những hệ số đầu tiên của $q$. Sau đó ta trở lại với $S(x)$. Ta nói rõ phải dừng chuỗi ở đâu, sai số ở đó nhỏ đến mức nào, và điều gì xảy ra khi $x$ quay quanh 0 trong mặt phẳng phức. Mục cuối tìm các nghiệm lớn của những phương trình như $x \tan x = 1$ và $W e^W = y$.

## Mục tiêu

Sau chương này bạn có thể:

- nói được một khai triển tiệm cận khẳng định điều gì, và không khẳng định điều gì;
- nhân, chia và lấy tích phân các khai triển, và nói được khi nào được phép lấy đạo hàm một khai triển;
- dựng một hàm chỉnh hình có khai triển cho trước;
- dùng bổ đề Watson với đối số thực và phức, kèm theo một cận sai số;
- khai triển một tích phân trên một vòng, và tìm các nghiệm của $w'' = q(x) w$ khi $x$ lớn;
- dừng một chuỗi phân kỳ ở chỗ tốt nhất, và ước lượng sai số;
- giải thích hiện tượng Stokes bằng hàm $S$;
- tìm các nghiệm lớn của một phương trình bằng phép lặp.

## Kiến thức cần có

Từ N1 bạn cần công thức Taylor và phép tích phân từng phần. Từ N4 bạn cần sự tồn tại toàn cục của nghiệm của phương trình tuyến tính (@thm:lvar-global) và số chiều của không gian nghiệm (@thm:lvar-dimension).

Từ N5 bạn cần định lý Cauchy (@thm:cint-simply-connected), [[cauchy-estimates|các ước lượng Cauchy]] (@thm:cif-estimates), [[identity-theorem|định lý đồng nhất]] (@thm:cif-identity), định lý Weierstrass về giới hạn (@thm:cif-weierstrass), định lý Riemann về [[removable-singularity|điểm kỳ dị bỏ được]] (@thm:laur-riemann-removable) và [[residue-theorem|định lý thặng dư]] (@thm:res-residue-theorem). Một bài tập dùng định lý Phragmén-Lindelöf từ N8 (@prop:uncp-phragmen-lindelof).

Từ Chương 1 của cuốn này bạn cần [[gamma-function|hàm gamma]], các tích phân chỉnh hình trên nửa đường thẳng (@lem:gmfn-parameter) và tích phân Hankel (@thm:gmfn-hankel). Không chứng minh nào dùng các Chương 2, 3 hay 4.

Với $x > 0$, ta ký hiệu lôgarit tự nhiên là $\ln x$. Với $z \ne 0$ phức, $\operatorname{Log} z = \ln |z| + i \operatorname{Arg} z$ là lôgarit chính với $-\pi < \operatorname{Arg} z \le \pi$, và $z^s = e^{s \operatorname{Log} z}$. Ta viết $\arg z$ nếu acgumen có thể ra ngoài khoảng này, và khi đó ta nói rõ lấy giá trị nào. *Mặt phẳng có vết cắt* là $\mathbb{C} \setminus (-\infty, 0]$.
