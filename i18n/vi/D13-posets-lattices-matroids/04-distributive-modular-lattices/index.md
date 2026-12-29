---
title: "Dàn: phân phối, môđula và nửa môđula"
source: content/D13-posets-lattices-matroids/04-distributive-modular-lattices/index.md
source_hash: "c52cd7d8"
translator: agent
reviewed_by: ""
---

Trong một dàn, hai phần tử bất kỳ có một hội và một giao, tức là một cận trên nhỏ nhất và một cận dưới lớn nhất. Với các ước của một số, đó là bội chung nhỏ nhất và ước chung lớn nhất, và chúng tuân theo cùng một luật phân phối như phép hợp và phép giao. Với các không gian con của một không gian vectơ, luật này không còn đúng, nhưng một luật yếu hơn vẫn đúng: luật môđula (modular law). Với các phân hoạch của một tập, ngay cả luật môđula cũng không đúng, nhưng vẫn còn lại một luật về hạng. Chương này nghiên cứu ba luật đó, tìm các dàn nhỏ phá vỡ hai luật đầu, và chỉ ra mỗi luật cho ta điều gì. @fig:dml-five cho thấy mọi dàn có năm phần tử. Hai dàn trong số đó chứa cả câu chuyện.

::: figure fig:dml-five {fig=d13-dml-five width=0.9}
Năm dàn có năm phần tử, vẽ thành biểu đồ Hasse với $\hat{0}$ ở dưới cùng. Từ trái sang phải: xích có năm phần tử, một hình vuông có thêm một phần tử mới ở trên cùng, một hình vuông có thêm một phần tử mới ở dưới cùng, ngũ giác $N_5$ và hình thoi $M_3$. Ba dàn đầu là dàn phân phối. Hình thoi là dàn môđula nhưng không phân phối, còn ngũ giác không phải là dàn môđula.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- chuyển qua lại giữa dàn xem như một thứ tự và dàn xem như một tập với hai phép toán, và dựng các dàn con, các tích, các dàn đối ngẫu và các dàn gồm các tập đóng;
- kiểm tra luật môđula cho một dàn hữu hạn bằng ngũ giác $N_5$, kiểm tra luật phân phối bằng $N_5$ và hình thoi $M_3$, và chứng minh cả hai phép thử;
- dùng phép đẳng cấu giữa các đoạn $[a \wedge b, a]$ và $[b, a \vee b]$ trong một dàn môđula, và bất đẳng thức về hạng của một dàn nửa môđula (semimodular lattice);
- chứng minh rằng dàn phân hoạch $\Pi_n$ là nửa môđula và, với $n \ge 4$, không phải là môđula;
- viết mỗi phần tử của một dàn hữu hạn thành một hội không thừa của các phần tử bất khả quy đối với hội, và chứng minh cái gì không đổi: số các hạng tử trong một dàn môđula, chính các hạng tử trong một dàn phân phối;
- quyết định khi nào một dàn môđula hữu hạn có phần bù, và đếm 18 phần tử mà ba phần tử sinh ra trong một dàn phân phối.

## Kiến thức cần có

Bạn cần thứ tự bộ phận, cận trên nhỏ nhất và cận dưới lớn nhất từ F1. Bạn cần [[lattice-order|dàn]] (@def:mob-lattice), [[poset-chain|xích]] và độ dài của xích (@def:mob-chain), [[poset-interval|đoạn]] (@def:mob-interval) và [[graded-poset|tập sắp thứ tự phân bậc]] với hàm hạng của nó (@def:mob-graded) từ Chương 9 của D2. Bốn dàn ở Chương 9 của D2 thường xuyên trở lại. Đó là [[boolean-lattice|dàn Boole]] $B_n$, [[divisor-lattice|dàn ước]] $D_n$, dàn các không gian con $L_n(p)$ của $\mathbb{F}_p^n$ và [[partition-lattice|dàn phân hoạch]] $\Pi_n$ (@def:mob-partition-lattice). @sec:dml-modular dùng các [[subspace|không gian con]] của một không gian vectơ và tổng của chúng từ A1, và một bài tập dùng hạng của ma trận. Bạn không cần Chương 1 của cuốn sách này.
