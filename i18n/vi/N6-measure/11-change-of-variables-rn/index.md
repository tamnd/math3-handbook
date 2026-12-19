---
title: Đổi biến trong $\mathbb{R}^n$
source: content/N6-measure/11-change-of-variables-rn/index.md
source_hash: "d9132b83"
translator: agent
reviewed_by: ""
---

Lấy ánh xạ $\varphi(x, y) = (x^2 - y^2, 2xy)$, ánh xạ bình phương số phức $x + iy$. Nó uốn lưới của hình vuông $Q = [0.5, 1.5] \times [0, 1]$ thành các ô cong, như vẽ trong @fig:cvar-opening. Mỗi ô nhỏ đi tới một miền gần như là một hình bình hành. Đạo hàm $D\varphi$ cho hình bình hành này, và diện tích của nó bằng $|\det D\varphi|$ nhân với diện tích của ô. Cộng các diện tích này lại, ta được diện tích của $\varphi(Q)$ là $\int_Q |\det D\varphi| \, dm = \int_Q 4(x^2 + y^2) \, dm = \frac{17}{3}$.

::: figure fig:cvar-opening {fig=n6-cvar-opening width=0.95}
Bên trái: hình vuông $Q$ với một lưới $5 \times 5$, và hình vuông nhỏ $S = [1.1, 1.3] \times [0.6, 0.8]$ được tô màu. Bên phải: ảnh của các đường lưới qua $\varphi$, và $\varphi(S)$ được tô màu. Hình bình hành nét đứt là ảnh của $S$ qua đạo hàm tại tâm của $S$. Diện tích $0.309$ của nó gần với diện tích $0.310$ của $\varphi(S)$.
:::

N2 đã chứng minh quy tắc này cho các hàm liên tục trên các tập đo được Jordan (@thm:change-of-variables). Chương này chứng minh nó cho mọi hàm khả tích, với độ đo của Chương 3 và định lý vi phân của Chương 10. Ta bắt đầu với các ánh xạ tuyến tính và thừa số $|\det T|$ (@sec:cvar-linear). Sau đó ta so sánh một khối lập phương nhỏ với ảnh của nó qua một ánh xạ lớp $C^1$, và chứng tỏ rằng các ánh xạ như vậy biến tập không thành tập không (@sec:cvar-cubes). Định lý đổi biến suy ra bằng cách lấy vi phân độ đo $E \mapsto m(\varphi(E))$ (@sec:cvar-theorem). Tọa độ cực cho độ đo trên mặt cầu (@sec:cvar-polar). Với độ đo đó, ta tìm diện tích của mặt cầu và thấy một vectơ Gauss trong số chiều cao nằm ở đâu (@sec:cvar-gaussian). Cuối cùng, ta tìm mật độ của một vectơ ngẫu nhiên sau một phép biến đổi (@sec:cvar-link-p1).

## Mục tiêu

Sau chương này bạn có thể:

- chứng minh $m(T(E)) = |\det T| \, m(E)$ cho một ánh xạ tuyến tính $T$ và một tập đo được $E$;
- chặn độ đo của ảnh của một khối lập phương nhỏ, và chứng minh rằng các ánh xạ Lipschitz biến tập không thành tập không;
- chứng minh công thức đổi biến cho một vi phôi lớp $C^1$ và mọi hàm khả tích;
- lấy tích phân trong tọa độ cực trong $\mathbb{R}^n$, và quyết định khi nào $|x|^{-a}$ khả tích;
- tính $\int e^{-|x|^2} \, dm$ và diện tích của mặt cầu đơn vị trong mỗi số chiều;
- tìm mật độ của $\varphi(X)$ cho một vectơ ngẫu nhiên $X$ có mật độ.

## Kiến thức cần có

Từ N2 bạn cần đạo hàm, các ánh xạ lớp $C^1$, bất đẳng thức giá trị trung bình, các vi phôi, định thức Jacobi và định lý hàm ngược (@def:class-c1-rn, @thm:mean-value-inequality, @def:diffeomorphism, @def:jacobian-determinant, @thm:inverse-function). Từ A1 bạn cần các ma trận sơ cấp và quy tắc nhân cho định thức (@thm:invertible-elementary, @thm:det-product). Từ Chương 2 bạn cần các hộp nhị phân và tính duy nhất của độ đo (@prop:salg-dyadic, @prop:salg-sigma-finite-uniqueness). Từ Chương 4, 5 và 6 bạn cần các độ đo ảnh, tích phân theo độ đo ảnh và theo phép tịnh tiến, và định lý hội tụ đơn điệu (@def:mfn-image, @prop:lint-translation, @thm:mct-monotone). Từ Chương 3 và 7 bạn cần độ đo Lebesgue trên $\mathbb{R}^n$ và định lý Tonelli (@thm:omeas-translation-unique, @prop:omeas-dilation, @thm:fub-tonelli). Từ Chương 9 và 10 bạn cần định lý Radon-Nikodym và các trung bình trên các tập co lại đều (@thm:radn-radon-nikodym, @prop:ldiff-nicely).
