---
title: "Định lý Hasse-Minkowski"
source: content/T5-local-fields/12-hasse-minkowski/index.md
source_hash: "8f27dcca"
translator: agent
reviewed_by: ""
---

Phương trình $5x^2 + 7y^2 = 13z^2$ có nghiệm nguyên không tầm thường hay không? Khi tìm thử, sau vài bước ta gặp $(3, 1, 2)$. Nhưng nếu tìm thử mà không thấy gì thì ta chưa chứng minh được điều gì. Với $3x^2 + 5y^2 = 7z^2$, bạn có thể tìm cả năm. Có một cách tốt hơn. Ta đặt câu hỏi trong $\mathbb{R}$ và trong các trường $\mathbb{Q}_p$, nơi Chương 11 trả lời nó bằng một vài dấu. Định lý của chương này nói rằng các câu trả lời trong những trường ấy quyết định câu trả lời trong $\mathbb{Q}$. Điều này đúng cho mọi phương trình bậc hai loại này, với số biến tùy ý.

::: figure fig:lhmk-opening {fig=t5-lhmk-opening width=0.73}
Đường cong $5X^2 + 7Y^2 = 13$ và các điểm hữu tỉ $(x/z, y/z)$ của nó với $z \leq 13$. Nghiệm $(3, 1, 2)$ cho điểm $(\frac32, \frac12)$ và ba ảnh đối xứng của điểm này. @sec:lhmk-opening cho thấy một điểm sinh ra mọi điểm khác như thế nào.
:::

@fig:lhmk-opening cho thấy các nghiệm nhỏ hiếm đến mức nào. Định lý này là của Minkowski đối với $\mathbb{Q}$ và của Hasse đối với mọi trường số. Ta chứng minh nó bằng ba công cụ. Công cụ thứ nhất là một công thức của Hilbert: tích của các dấu trên mọi chỗ bằng $1$. Đây là luật thuận nghịch của Gauss ở một dạng mới. Công cụ thứ hai là định lý Dirichlet về số nguyên tố trong cấp số cộng. Công cụ thứ ba là xấp xỉ yếu. Nhờ chúng, ta xây dựng được một số hữu tỉ có tính chất cho trước tại từng chỗ.

Sau đó ta áp dụng định lý. Nó cho biết một dạng biểu diễn những số nào, và khi nào hai dạng tương đương. Nó chứng minh rằng một số là tổng của ba bình phương nếu số đó không có dạng $4^a(8b + 7)$. Cuối chương, ta xem định lý dừng lại ở đâu. Với các phương trình bậc $4$, nguyên lý này không còn đúng, và ta chứng minh điều đó cho một phương trình. Với các dạng toàn phương trên $\mathbb{Z}$, nó cũng không còn đúng, theo một cách mà ta mô tả được.

## Mục tiêu

Sau chương này bạn có thể:

- tìm mọi chỗ mà tại đó một đường cônic không có điểm, và dùng tính chất số chỗ này là số chẵn;
- quyết định xem một dạng toàn phương trên $\mathbb{Q}$ có nghiệm hữu tỉ hay không, và tìm một nghiệm cho một đường cônic;
- quyết định xem một dạng có biểu diễn một số hay không, và hai dạng có tương đương trên $\mathbb{Q}$ hay không;
- biến một nghiệm hữu tỉ của $x^2 + y^2 + z^2 = n$ thành một nghiệm nguyên;
- chứng minh rằng một phương trình có nghiệm tại mọi chỗ nhưng không có nghiệm trong $\mathbb{Q}$;
- giải thích sự khác nhau giữa tương đương trên $\mathbb{Q}$, trên mọi $\mathbb{Z}_p$ và trên $\mathbb{Z}$.

## Kiến thức cần có

Từ Chương 11, bạn cần ký hiệu Hilbert và các công thức của nó (@def:lqfm-symbol, @thm:lqfm-formulas), bất biến Hasse (@def:lqfm-hasse), và các kết quả về nghiệm và về lớp của các dạng (@thm:lqfm-isotropy, @thm:lqfm-classification). Từ Chương 1, bạn cần xấp xỉ yếu (@thm:labs-weak-approximation). Từ T1, bạn cần luật thuận nghịch bậc hai (@thm:rcp-reciprocity), và từ T2, định lý về các đường cônic (@thm:padl-ternary) và định lý Dirichlet (@thm:dzet-dirichlet).

Trong chương này, $v$ là một chỗ của $\mathbb{Q}$. Nó là một số nguyên tố $p$ hoặc $v = \infty$, và $\mathbb{Q}_\infty = \mathbb{R}$. Một *nghiệm* của một dạng là một vectơ $x \neq 0$ với $Q(x) = 0$, và một dạng có nghiệm là dạng đẳng hướng. Một dạng $Q$ trên $\mathbb{Q}$ cũng là một dạng trên mỗi $\mathbb{Q}_v$. Ta viết $d(Q)$ cho biệt thức của nó trong $\mathbb{Q}^\times/\mathbb{Q}^{\times 2}$ và $\varepsilon_v(Q)$ cho bất biến Hasse trên $\mathbb{Q}_v$. Với $v = \infty$, bất biến này cũng là tích của các ký hiệu như vậy. Với một dạng có $s$ hệ số âm, tích này bằng $(-1)^{s(s - 1)/2}$, nên theo @thm:form-sylvester nó chỉ phụ thuộc vào dạng. Quy tắc @eq:lqfm-hasse-sum cũng đúng cho nó. Ta viết $\langle a_1, \dots, a_n \rangle$ cho dạng $a_1x_1^2 + \dots + a_nx_n^2$ với $a_i \neq 0$.
