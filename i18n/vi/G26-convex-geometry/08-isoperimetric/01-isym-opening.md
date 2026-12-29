---
title: "Câu hỏi của Dido"
source: content/G26-convex-geometry/08-isoperimetric/01-isym-opening.md
source_hash: "435113a5"
translator: agent
reviewed_by: ""
---

## Một sợi dây quanh một cánh đồng

Trong Quyển 1 của trường ca Aeneid, Virgil kể rằng dân của Dido đến bờ biển châu Phi. Họ mua đất ở đó, "taurino quantum possent circumdare tergo", tức là phần đất mà họ có thể bao quanh bằng tấm da của một con bò đực. Từ cuộc mua bán này họ gọi nơi đó là Byrsa (các dòng 365 đến 368 của [@vergil2026]). Văn bản không nói họ dùng tấm da như thế nào. Câu hỏi mà các nhà toán học rút ra từ câu chuyện là: một sợi dây có độ dài $L$, và hai đầu của nó được buộc vào nhau. Đường cong đóng nào làm bằng sợi dây bao quanh diện tích lớn nhất?

Ba câu trả lời dễ nghĩ tới là một hình vuông, một lục giác đều và một đường tròn. Hình vuông có cạnh $L/4$ và diện tích $L^2/16$. Lục giác đều có cạnh $L/6$ và gồm sáu tam giác đều có diện tích $\frac{\sqrt{3}}{4} (L/6)^2$, nên diện tích của nó là $L^2/(8\sqrt{3})$. Đường tròn có bán kính $L/(2\pi)$ và diện tích $L^2/(4\pi)$. Với $L = 1$, các diện tích này là

$$ 0.0625 , \qquad 0.0722 , \qquad 0.0796 . $$

Vậy lục giác tốt hơn hình vuông, và đường tròn tốt hơn cả hai, như trong @fig:isym-dido. Thương $L^2/(4\pi A)$ của một đường cong có độ dài $L$ bao quanh diện tích $A$ bằng $1$ với đường tròn. Lấy đa giác đều $m$ cạnh có bán kính ngoại tiếp $1$. Cạnh của nó là $2 \sin(\pi/m)$ và diện tích của nó là $\frac{m}{2} \sin(2\pi/m)$, nên

$$ \frac{L^2}{4\pi A} = \frac{4 m^2 \sin^2(\pi/m)}{2\pi m \sin(2\pi/m)} = \frac{m \tan(\pi/m)}{\pi} . $$

Thương này bằng $1.6540$ khi $m = 3$, bằng $1.2732$ khi $m = 4$ và bằng $1.1027$ khi $m = 6$, và nó dần tới $1$ khi $m \to \infty$. Nó là nghịch đảo của tỉ số đẳng chu trong @prop:gpc-polygons.

Bất đẳng thức đẳng chu nói rằng không đường cong nào có độ dài $L$ bao quanh diện tích lớn hơn $L^2/(4\pi)$. Tập sách G3 chứng minh điều này cho các đường cong đóng trơn trên hữu hạn mảnh (@thm:gpc-isoperimetric). Trong chương này ta chứng minh nó cho các vật thể lồi trong mọi số chiều, và chứng minh rằng chỉ các hình cầu cho dấu bằng.

## Các khối đặc

Trong không gian, câu hỏi là về một mặt bao quanh một thể tích. Một hình cầu bán kính $r$ có diện tích mặt $S = 4\pi r^2$ và thể tích $V = \frac{4\pi}{3} r^3$, nên $S^3 = 64 \pi^3 r^6 = 36\pi V^2$. Với các khối khác, ta so sánh $S^3$ với $36 \pi V^2$. Bảng sau cho năm khối đa diện đều có cạnh $1$. Chương trình `examples/G26/isoperimetric` tính cột cuối.

| Khối | Các mặt | $S$ | $V$ | $S^3/(36\pi V^2)$ |
| --- | --- | --- | --- | --- |
| tứ diện đều | 4 tam giác | $\sqrt{3}$ | $\sqrt{2}/12$ | $3.3080$ |
| hình lập phương | 6 hình vuông | $6$ | $1$ | $1.9099$ |
| bát diện đều | 8 tam giác | $2\sqrt{3}$ | $\sqrt{2}/3$ | $1.6540$ |
| thập nhị diện đều | 12 ngũ giác | $3\sqrt{25 + 10\sqrt{5}}$ | $(15 + 7\sqrt{5})/4$ | $1.3250$ |
| nhị thập diện đều | 20 tam giác | $5\sqrt{3}$ | $5(3 + \sqrt{5})/12$ | $1.2066$ |

Thương giảm khi số mặt tăng, và hình cầu có thương $1$, như trong @fig:isym-solids. Mỗi khối đa diện đều có một hình cầu nội tiếp, với một bán kính $r$ nào đó, tiếp xúc với mọi mặt. Các hình chóp có đáy là các mặt và đỉnh tại tâm có chiều cao $r$, nên $V = Sr/3$. Khi đó

$$ \frac{S^3}{36\pi V^2} = \frac{27 V^3}{36 \pi r^3 V^2} = \frac{V}{\frac{4\pi}{3} r^3} , $$

tức là thể tích của khối chia cho thể tích của hình cầu bên trong nó. @sec:isym-lindelof cho thấy điều này không phải là ngẫu nhiên: một đa diện lồi ngoại tiếp một hình cầu có diện tích mặt nhỏ nhất trong các đa diện lồi có cùng các hướng của mặt tối đa.

::: figure fig:isym-solids {fig=g26-isym-solids width=0.95}
Năm khối đa diện đều và hình cầu, mỗi khối có thương $S^3/(36\pi V^2)$ của nó: $3.3080$, $1.9099$, $1.6540$, $1.3250$, $1.2066$ và $1$.
:::

## Kế hoạch của chương

Với một vật thể lồi $K \subseteq \mathbb{R}^n$, bất đẳng thức có dạng $S(K)^n \ge n^n \kappa_n \operatorname{vol}(K)^{n-1}$, trong đó $\kappa_n = \operatorname{vol}(B)$. Khi $n = 2$, diện tích mặt $S(K)$ là chu vi $L$ và $\kappa_2 = \pi$, nên bất đẳng thức là $L^2 \ge 4\pi A$. Khi $n = 3$, nó là $S^3 \ge 27 \cdot \frac{4\pi}{3} V^2 = 36\pi V^2$.

@sec:isym-surface chứng minh rằng diện tích mặt $S(K)$ của Chương 6 đo biên của $K$. @sec:isym-theorem chứng minh bất đẳng thức và tìm trường hợp dấu bằng xảy ra. @sec:isym-steiner đưa mỗi vật thể tới gần một hình cầu bằng phép đối xứng hóa Steiner và cho một chứng minh thứ hai. @sec:isym-width so sánh thể tích với đường kính và với bề rộng trung bình. @sec:isym-bonnesen chứng minh bất đẳng thức Bonnesen, bất đẳng thức chặn khoảng cách từ một vật thể phẳng tới một hình tròn bởi $L^2 - 4\pi A$. @sec:isym-lindelof trả lời câu hỏi của Dido cho các đa diện lồi có các hướng của mặt tối đa cho trước, và @sec:isym-stability phát biểu một dạng sắc cho các vật thể gần hình cầu.

::: check chk:isym-opening

1. Một sợi dây có độ dài $1$ bao quanh một hình chữ nhật có các cạnh $a$ và $\frac12 - a$. Giá trị $a$ nào cho diện tích lớn nhất, và diện tích đó bằng bao nhiêu?
2. Tìm $S^3/(36\pi V^2)$ của hình lập phương từ công thức $V/(\frac{4\pi}{3} r^3)$ với hình cầu nội tiếp.
3. Tìm $L^2/(4\pi A)$ của tam giác đều trực tiếp từ cạnh và chiều cao của nó.
:::
