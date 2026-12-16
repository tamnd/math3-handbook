---
title: Định lý Stone-Weierstrass
source: content/N3-real-analysis/14-stone-weierstrass/index.md
source_hash: "1e7c4023"
translator: agent
reviewed_by: ""
---

Các đa thức xấp xỉ được những hàm liên tục nào, và trên những không gian nào? Năm 1885, Weierstrass chứng minh rằng các đa thức xấp xỉ đều mỗi hàm liên tục trên $[a, b]$. N1 đã chứng minh điều này bằng các đa thức Bernstein. Năm 1898, Henri Lebesgue nhận thấy rằng toàn bộ khó khăn nằm ở một hàm duy nhất: giá trị tuyệt đối $|x|$ trên $[-1, 1]$. Một hàm liên tục trên $[a, b]$ gần một đường gấp khúc, và một đường gấp khúc là tổng của một hàm tuyến tính và các bội của $|x - c|$. @fig:sw-opening cho thấy các đa thức theo $x^2$ tiến tới $|x|$. Chúng đến từ phép lặp cho $\sqrt t$ trong N1.

::: figure fig:sw-opening {fig=n3-sw-opening width=0.85}
Hàm $|x|$ trên $[-1, 1]$ (màu xám) và các đa thức $p_n(x^2)$ với $n = 1$, $2$ và $3$, có bậc $2$, $4$ và $8$. Ở đây $p_n$ là các đa thức của N1 tiến tới $\sqrt t$ trên $[0, 1]$. Các sai số lớn nhất là $0.5$, $0.2590$ và $0.1761$, tại $x = \pm 1$, $x = \pm 0.539$ và $x = \pm 0.376$.
:::

Năm 1937, Marshall Stone biến ý tưởng này thành một định lý trên mọi không gian mêtric compact $K$. Một tập các hàm liên tục trên $K$ đóng với phép cộng, phép nhân và phép nhân với vô hướng là trù mật trong $C(K)$ ngay khi nó tách điểm và không triệt tiêu tại điểm nào. Chứng minh dùng $|x|$ để tạo ra giá trị lớn nhất và giá trị nhỏ nhất của các hàm, và dùng tính compact để chỉ cần hữu hạn hàm như vậy. Định lý bao gồm các đa thức nhiều biến, các đa thức lượng giác trên đường tròn và nhiều đại số hàm khác.

Phần cuối của chương đặt một câu hỏi chặt hơn. Với một bậc $n$ cố định, đa thức nào gần $f$ nhất? Chebyshev trả lời năm 1854: sai số của đa thức tốt nhất đạt giá trị tuyệt đối lớn nhất của nó $n + 2$ lần, với dấu xen kẽ. Điều này dẫn tới các đa thức Chebyshev và tới thuật toán trao đổi của Remez, thuật toán tính xấp xỉ tốt nhất. Chương kết thúc bằng một cái nhìn lại toàn bộ cuốn sách.

## Mục tiêu

Sau chương này bạn có thể:

- chứng minh định lý Weierstrass bằng các nhân Landau, và so sánh chứng minh này với chứng minh bằng đa thức Bernstein của N1;
- quyết định một đại số hàm có tách điểm và không triệt tiêu tại điểm nào hay không;
- chứng minh rằng bao đóng của một đại số hàm là một dàn, nhờ các đa thức tiến tới $\sqrt t$;
- chứng minh định lý Stone-Weierstrass, ở dạng thực và ở dạng phức, và áp dụng nó cho các đa thức nhiều biến và cho các đa thức lượng giác;
- chứng minh rằng $C(K)$ khả li với mỗi không gian mêtric compact $K$;
- đặc trưng xấp xỉ đều tốt nhất với một bậc cho trước bằng tính dao động đều, và tính nó bằng thuật toán Remez.

## Kiến thức cần có

Từ N1, bạn cần các đa thức Bernstein và định lý Weierstrass (@def:bernstein-polynomial, @thm:weierstrass-approximation), phép lặp cho $\sqrt t$ cùng cận sai số của nó (@eq:fs-sqrt-iteration, @exr:fs-sqrt-bound), bất đẳng thức Bernoulli (@ex:mvt-bernoulli) và định lý giá trị trung gian (@thm:intermediate-value). Từ cuốn sách này, bạn cần các không gian mêtric compact và các hệ quả của chúng (@thm:mcont-extreme-value, @thm:mcont-heine-cantor, @prop:cpt-separable, @prop:cpt-product-two). Bạn cũng cần không gian Banach $C(K)$ (@thm:nsp-ck-banach), định lý Dini (@prop:fs-dini, @prop:nsp-dini) và tính compact của các tập đóng bị chặn trong không gian hữu hạn chiều (@cor:nsp-finite-dim). @sec:sw-complex dùng số phức và công thức $e^{i\theta} = \cos\theta + i \sin\theta$.
