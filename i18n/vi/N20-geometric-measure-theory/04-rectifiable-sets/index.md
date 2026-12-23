---
title: "Tập khả trường"
source: content/N20-geometric-measure-theory/04-rectifiable-sets/index.md
source_hash: "872081cc"
translator: agent
reviewed_by: ""
---

Một sợi dây uốn cong, màng của một bong bóng xà phòng và một đám bụi đều có kích thước. Với hai vật đầu, ta còn biết một hướng tại hầu hết mọi điểm: tiếp tuyến hoặc mặt phẳng tiếp xúc. Đám bụi không có hướng nào. @fig:rcfb-opening cho thấy một đường cong có độ dài vô hạn và ba bước dựng một đám bụi như vậy. Chương này tìm các tập có cả hai thứ: độ đo hữu hạn và mặt phẳng tiếp xúc tại hầu hết mọi điểm.

::: figure fig:rcfb-opening {fig=n20-rcfb-opening width=0.95}
(a) Bước thứ năm của đường cong Koch. (b) đến (d) Các bước $F_1$, $F_2$ và $F_3$ của tập bốn góc. Tập $F$ có độ dài nằm giữa $1.34$ và $1.42$, nhưng nó không chứa cung nào.
:::

Đó là các tập khả trường. Chúng không nhất thiết trơn, đóng hay liên thông, thế mà công thức diện tích và công thức đối diện tích vẫn đúng trên chúng.

## Mục tiêu

Sau chương này bạn có thể:

- phủ một tập khả trường bằng các mặt lớp $C^1$, sai khác một tập có độ đo không;
- tìm các mặt phẳng tiếp xúc xấp xỉ, và chứng minh rằng chúng tồn tại hầu khắp nơi;
- dùng công thức diện tích và công thức đối diện tích trên một tập khả trường;
- chứng tỏ từ các mặt phẳng tiếp xúc rằng một tập hoặc một độ đo là khả trường;
- chia một tập có độ đo hữu hạn thành một phần khả trường và một phần thuần túy không khả trường (purely unrectifiable);
- chứng minh rằng hầu hết mọi hình chiếu của tập bốn góc là các tập có độ đo không;
- mô tả một tập compact liên thông có độ dài hữu hạn bằng một đường cong, và chứng minh rằng độ dài nửa liên tục dưới trên các tập như vậy;
- tính các số beta (beta number), và phát biểu điều chúng nói về các đường cong.

## Kiến thức cần có

Từ N6: độ đo Hausdorff dưới các ánh xạ Lipschitz và các phép đồng dạng (@prop:haus-lipschitz, @prop:haus-scaling), số chiều (@thm:haus-jump) và các tập tự đồng dạng (@thm:haus-self-similar). Cũng từ N6: tính chính quy trong (@prop:rmk-inner-finite), các điểm mật độ (@thm:ldiff-density), hội tụ bị trội (@thm:mct-dominated) và định lý Radon-Nikodym (@thm:radn-radon-nikodym). Một ví dụ dùng các chữ số độc lập (@prop:fub-independent-sequences), bất đẳng thức Markov (@prop:lint-markov) và bổ đề Borel-Cantelli (@prop:mct-borel-cantelli). Từ N3: các khoảng là ảnh của các tập liên thông (@cor:mcon-ivt), khoảng cách Hausdorff (@def:cmap-hausdorff-distance, @thm:cmap-hausdorff-complete), tính compact (@thm:cpt-sequential-equivalence), và định lý Arzelà-Ascoli (@thm:asc-arzela-ascoli). Cũng từ N3: định lý hàm ngược và định lý hàm ẩn (@thm:bder-inverse-function, @thm:bder-implicit-function), và cho một bài tập, biến phân toàn phần (@def:bv-bounded-variation, @prop:bv-additive).

Từ Chương 1: độ đo Hausdorff với hằng số của nó (@eq:hcov-hausdorff), giới hạn yếu-sao (@def:hcov-weak-star, @prop:hcov-weak-limits, @thm:hcov-weak-compactness), đạo hàm của các độ đo (@thm:hcov-differentiation) và mật độ (@sec:hcov-densities, @thm:hcov-density-comparison, @cor:hcov-density-bounds). Từ Chương 2: việc mở rộng các ánh xạ Lipschitz (@thm:lipf-kirszbraun), định lý Rademacher (@thm:lipf-rademacher), việc xấp xỉ bằng các ánh xạ lớp $C^1$ (@thm:lipf-lusin) và đạo hàm trên một tập mức (@exr:lipf-level). Từ Chương 3: Jacobi (@def:arco-jacobian), công thức diện tích cùng phép đổi biến của nó (@thm:arco-area, @cor:arco-change), và độ dài của một đường cong Lipschitz (@prop:arco-surfaces). Cũng từ chương đó: bất đẳng thức Eilenberg (@thm:arco-eilenberg) và công thức đối diện tích (@thm:arco-coarea).

Độ đo $\mathcal{H}^s$ được chuẩn hóa như trong @def:hcov-hausdorff. Ta viết $\mathbf{G}(n, m)$ cho tập các không gian con tuyến tính của $\mathbb{R}^n$ có số chiều $m$. Ta cũng viết $P_T$ cho phép chiếu trực giao lên $T$, và $T^\perp$ cho phần bù trực giao. Độ đo $\mu \llcorner E$ là thu hẹp $A \mapsto \mu(A \cap E)$, và $\omega_m$ là thể tích của hình cầu đơn vị của $\mathbb{R}^m$. Độ đo Lebesgue của một tập $A$ là $|A|$. Đồ thị của $\varphi \colon U \to T^\perp$ với $U \subset T$ là tập các điểm $u + \varphi(u)$.
