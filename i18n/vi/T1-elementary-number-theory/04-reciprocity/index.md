---
title: Luật thuận nghịch bậc hai
source: content/T1-elementary-number-theory/04-reciprocity/index.md
source_hash: "59be47c3"
translator: agent
reviewed_by: ""
---

Lấy các số nguyên tố lẻ $p = 7$ và $q = 11$, và vẽ các điểm nguyên $(x, y)$ với $1 \leq x \leq 3$ và $1 \leq y \leq 5$, như trong @fig:rcp-opening. Đường chéo từ $(0, 0)$ tới $(7/2, 11/2)$ không đi qua điểm nguyên nào. Nó để lại 8 điểm bên dưới và 7 điểm bên trên, tổng cộng 15 điểm. Hình vẽ này quyết định cùng lúc hai câu hỏi: 7 có là số chính phương modulo 11 không, và 11 có là số chính phương modulo 7 không?

::: figure fig:rcp-opening {fig=t1-rcp-opening width=0.55}
15 điểm nguyên của hình chữ nhật $1 \leq x \leq 3$, $1 \leq y \leq 5$ với $p = 7$ và $q = 11$. Đường chéo có hệ số góc $11/7$ để lại 8 điểm bên dưới (màu xanh) và 7 điểm bên trên (màu cam). Tổng $3 \cdot 5 = 15$ là số lẻ, nên $\left(\frac{7}{11}\right)$ và $\left(\frac{11}{7}\right)$ khác nhau.
:::

Câu trả lời là luật thuận nghịch bậc hai. Với hai số nguyên tố lẻ $p$ và $q$, các ký hiệu $\left(\frac{p}{q}\right)$ và $\left(\frac{q}{p}\right)$ bằng nhau, trừ khi cả hai số nguyên tố đều $\equiv 3 \pmod 4$, và khi đó chúng trái dấu. Euler tìm ra luật này từ các bảng số, Legendre phát biểu nó dưới dạng ta dùng, và Gauss chứng minh nó đầu tiên, năm 1796. Ông gọi nó là định lý cơ bản, và đưa ra tám chứng minh cho nó.

Chương này phát biểu luật và chỉ ra cách nó tính các ký hiệu Legendre, không cần căn bậc hai và không cần lũy thừa lớn. Sau đó ta đưa ra hai chứng minh. Chứng minh thứ nhất đếm các điểm nguyên, như trong hình trên, bằng bổ đề Eisenstein. Chứng minh thứ hai dùng tổng Gauss, tổng của các giá trị $\pm 1$ của ký hiệu Legendre có trọng số là các lũy thừa của một căn của đơn vị, và nó làm việc với các đa thức modulo $q$. Ký hiệu Jacobi mở rộng ký hiệu Legendre cho các môđun lẻ và tính nó giống như thuật toán Euclid. Ta kết thúc với các số nguyên tố chia hết $n^2 + 1$ và các đa thức khác, và với phép thử Pépin cho số Fermat.

## Mục tiêu

Sau chương này, bạn có thể:

- phát biểu luật thuận nghịch bậc hai và hai luật bổ sung của nó, và dùng chúng để tính các ký hiệu Legendre;
- tìm các số nguyên tố $p$ sao cho một $a$ cho trước là số chính phương modulo $p$, dưới dạng các lớp của $p$ modulo $4|a|$;
- chứng minh luật bằng cách đếm điểm nguyên với bổ đề Eisenstein;
- tính một tổng Gauss bậc hai, chứng minh $g^2 = \left(\frac{-1}{p}\right) p$, và chứng minh luật bằng tổng Gauss;
- tính một ký hiệu Jacobi mà không cần phân tích ra thừa số, và biết vì sao nó có thể bằng 1 với một số không chính phương;
- mô tả các số nguyên tố chia hết các giá trị của $n^2 + 1$, $n^2 - 2$ và $n^2 + n + 1$.

## Kiến thức cần có

Từ Chương 3, bạn cần [[quadratic-residue|thặng dư bậc hai]], [[legendre-symbol|ký hiệu Legendre]], [[euler-criterion|tiêu chuẩn Euler]], [[gauss-lemma-residues|bổ đề Gauss]], các giá trị của $\left(\frac{-1}{p}\right)$ và $\left(\frac{2}{p}\right)$ (@thm:qres-supplements) và tổng của @prop:qres-quadratic-sum. Từ Chương 1, bạn cần [[unit-mod-n|phần tử khả nghịch]] và [[polynomial-congruence|phương trình đồng dư đa thức]]. Từ F1, bạn cần [[congruence|đồng dư]], [[euclidean-algorithm|thuật toán Euclid]], [[fermat-little-theorem|định lý Fermat nhỏ]] và [[binomial-coefficient|hệ số nhị thức]]. @sec:rcp-gauss-sums dùng các căn phức của đơn vị $e^{2\pi i k/p}$ đã học ở phổ thông.
