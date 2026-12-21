---
title: "Tích cup"
source: content/G5-algebraic-topology/10-cup-products/index.md
source_hash: "4280943f"
translator: agent
reviewed_by: ""
---

Các đối xích là những hàm, và chương này nhân chúng với nhau. Phép nhân làm cho đối đồng điều của một không gian thành một vành, và vành này có thể phân biệt những không gian có cùng các nhóm. Trên mặt xuyến, tích của hai lớp bậc $1$ đếm các điểm mà hai đường cong gặp nhau, còn trên tổng nêm $S^1 \vee S^1 \vee S^2$ mọi tích như vậy đều bằng không (@fig:cup-opening).

::: figure fig:cup-opening {fig=g5-cup-opening width=0.9}
(a) Mặt xuyến $T^2$ với các đường cong $a$ và $b$, gặp nhau tại một điểm. (b) Tổng nêm $W = S^1 \vee S^1 \vee S^2$ của hai đường tròn và một mặt cầu, với các đường tròn $a$ và $b$. Cả hai không gian đều có một ô $0$ chiều, hai ô $1$ chiều và một ô $2$ chiều, và có cùng các nhóm đồng điều và đối đồng điều.
:::

Mục 10.1 nêu câu hỏi. Mục 10.2 định nghĩa tích cup bằng mặt trước và mặt sau của một đơn hình, và chứng minh các quy tắc của nó. Mục 10.3 tính vành của các mặt, của $\mathbb{R}P^2$ và của các tổng nêm. Mục 10.4 chứng minh công thức Künneth cho các tích. Mục 10.5 tìm vành của các không gian xạ ảnh. Mục 10.6 dùng vành của $\mathbb{R}P^n$ để chứng minh định lý Borsuk-Ulam, và Mục 10.7 định nghĩa bất biến Hopf.

## Mục tiêu

Sau chương này, bạn có thể:

- tính tích cup của các đối xích trên một phức Delta, bằng tay và bằng gói Go `cup`;
- tìm vành của mặt xuyến, của các mặt $M_g$, của $\mathbb{R}P^2$ và của chai Klein, và của các tổng nêm;
- dùng tính giao hoán phân bậc và tính tự nhiên để chứng tỏ rằng hai không gian có cùng các nhóm lại không tương đương đồng luân;
- tính vành của một tích các không gian bằng công thức Künneth, chẳng hạn vành của $T^n$;
- chứng minh rằng vành của $\mathbb{R}P^n$ và của $\mathbb{C}P^n$ là các vành đa thức chặt cụt;
- chứng minh định lý Borsuk-Ulam và định lý bánh mì kẹp thịt;
- tính bất biến Hopf của ánh xạ Hopf $S^3 \to S^2$.

## Kiến thức cần có

Từ Chương 9 bạn cần các đối xích và đối đồng điều (@def:coh-cohomology, @thm:coh-cohomology-axioms) và trường hợp tự do (@prop:coh-free-case, @cor:coh-quasi-iso). Bạn cũng cần đối đồng điều của các phức Delta và các phức CW (@prop:coh-cellular), và các nhóm của $\mathbb{R}P^n$ (@prop:coh-rpn). Từ Chương 8 bạn cần đồng điều tế bào của các mặt và của $\mathbb{C}P^n$ (@prop:cell-surfaces, @prop:cell-cpn). Từ Chương 7 bạn cần các xích nhỏ (@prop:exc-small-chains), các cặp tốt (@prop:exc-good-pair-quotient) và đồng điều của một tổng nêm (@eq:exc-wedge). Từ Chương 6 bạn cần các phức Delta (@def:shom-delta-complex) và phức Delta của mặt xuyến (@prop:shom-torus). Từ Chương 5 bạn cần các ô của các không gian xạ ảnh (@prop:cw-projective), và từ Chương 4 các tầng của một phép phủ (@prop:covr-sheets). Từ A2 bạn cần đại số ngoài (@def:wedge-exterior-algebra).
