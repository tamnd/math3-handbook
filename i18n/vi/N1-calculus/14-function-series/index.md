---
title: Dãy hàm và chuỗi hàm
source: content/N1-calculus/14-function-series/index.md
source_hash: "754cea1c"
translator: agent
reviewed_by: ""
---

Chương 4 cộng vô hạn số. Chương này cộng vô hạn hàm. Ví dụ đầu tiên là chuỗi hình học: với mỗi $x$ thỏa $|x| < 1$,
$$ 1 + x + x^2 + x^3 + \cdots = \frac{1}{1 - x} , $$
nên một tổng các đa thức cho ta một hàm mới. Chương 15 xây dựng chuỗi lũy thừa từ ý tưởng này, và Chương 16 định nghĩa $\exp$, $\sin$ và $\cos$ là những tổng như vậy. Trước đó ta phải biết những tính chất nào của các số hạng được truyền sang tổng. Câu trả lời không phải là “tất cả”. @fig:fs-xn-pointwise vẽ các lũy thừa $x^n$ trên $[0, 1]$. Mỗi hàm đều liên tục, và tại mỗi điểm chúng có giới hạn, nhưng hàm giới hạn có bước nhảy tại $x = 1$.

::: figure fig:fs-xn-pointwise {fig=n1-xn-pointwise width=0.8}
Đồ thị của $x^n$ trên $[0, 1]$ với $n = 1, 2, 4, 8, 32$. Tại mỗi $x < 1$, các giá trị dần tới 0; tại $x = 1$, tất cả đều bằng 1. Hàm giới hạn bằng 0 trên $[0, 1)$ và bằng 1 tại 1 (đường xám đậm và chấm đặc). Khi $n$ càng lớn, đồ thị càng nằm sát 0 lâu hơn trước khi đi lên 1.
:::

Trước hết, chương này làm rõ câu “một dãy hàm hội tụ” theo hai cách. Hội tụ điểm xét từng điểm một, và nó làm mất tính liên tục, tích phân và đạo hàm. Hội tụ đều đòi hỏi một $N$ dùng được cho mọi điểm cùng lúc, và nó giữ được tính liên tục và tích phân. Đạo hàm cần sự hội tụ đều của các đạo hàm. Tiêu chuẩn M Weierstrass suy ra sự hội tụ đều của một chuỗi hàm từ một chuỗi số. Nhờ nó, ta xây dựng một hàm liên tục không có đạo hàm tại bất kỳ điểm nào. Mục cuối chứng minh rằng mỗi hàm liên tục trên $[a, b]$ là giới hạn đều của các đa thức, bằng đa thức Bernstein và một thuật toán tính chúng.

## Mục tiêu

Học xong chương này, bạn có thể:

- tìm giới hạn điểm của một dãy hàm, và dùng chuẩn đều $\lVert f_n - f \rVert_D$ để quyết định sự hội tụ có đều hay không: bằng một cận, hoặc bằng những điểm luôn cách xa giới hạn;
- chứng minh rằng giới hạn đều của các hàm liên tục là hàm liên tục, và dùng định lý Dini để suy ra hội tụ đều từ hội tụ đơn điệu;
- đổi thứ tự giữa giới hạn và tích phân, giữa giới hạn và đạo hàm, khi các điều kiện của định lý được thỏa mãn, và đưa ra phản ví dụ khi các điều kiện không thỏa mãn;
- chứng minh sự hội tụ đều của một chuỗi hàm bằng tiêu chuẩn M Weierstrass, kèm một cận cho sai số của tổng riêng;
- giải thích vì sao hàm Takagi liên tục và không có đạo hàm tại bất kỳ điểm nào;
- tính đa thức Bernstein bằng thuật toán de Casteljau, và dùng chúng để chứng minh định lý xấp xỉ Weierstrass.

## Kiến thức cần có

Bạn cần giới hạn của dãy (@def:sequence-limit), sự kiện giới hạn giữ nguyên bất đẳng thức không ngặt (@prop:limit-preserves-le), dãy Cauchy và tiêu chuẩn Cauchy (@thm:cauchy-criterion), và định lý Bolzano-Weierstrass (@thm:bolzano-weierstrass), tất cả đều ở Chương 2 và Chương 3. Từ Chương 4, bạn cần chuỗi số (@def:series-converges), chuỗi hình học (@prop:ser-geometric), tiêu chuẩn so sánh (@thm:comparison-test) và tiêu chuẩn Cauchy cho chuỗi (@prop:ser-cauchy). Từ Chương 5 và Chương 6, bạn cần tính liên tục (@def:continuous-at, @cor:cont-sequential), định lý giá trị lớn nhất nhỏ nhất (@thm:extreme-value) và tính liên tục đều (@def:uniformly-continuous, @thm:heine-cantor). @sec:fs-integrals-derivatives dùng đạo hàm (@def:derivative) của Chương 7, tích phân Riemann (@def:riemann-integral) của Chương 10 và định lý cơ bản của giải tích (@thm:ftc-first, @thm:ftc-second) của Chương 11. Các hàm $\sin$ và $\cos$ chỉ xuất hiện trong các ví dụ; Chương 16 định nghĩa chúng.
