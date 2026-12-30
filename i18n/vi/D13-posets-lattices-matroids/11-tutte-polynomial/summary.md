---
title: "Tóm tắt"
source: content/D13-posets-lattices-matroids/11-tutte-polynomial/summary.md
source_hash: "c63d6c30"
translator: agent
reviewed_by: ""
---

- Các cây khung và các cách tô màu đúng của một đồ thị tuân theo cùng một luật xóa và co, và cả hai số đếm đi qua cùng một cây các đồ thị nhỏ (@sec:ttp-opening).
- Đa thức Tutte $T(M; x, y)$ là một tổng theo mọi tập con của $E$, và $R(M; u, v) = T(M; u + 1, v + 1)$ là đa thức sinh theo hạng (@def:ttp-tutte). Tính đối ngẫu đổi chỗ $x$ và $y$, và một tổng trực tiếp cho một tích (@prop:ttp-duality, @prop:ttp-sum).
- Nếu $e$ không là phần tử khuyên và cũng không là phần tử đối khuyên, thì $T(M) = T(M \setminus e) + T(M / e)$. Một phần tử đối khuyên cho thừa số $x$, và một phần tử khuyên cho thừa số $y$ (@thm:ttp-recursion).
- Các giá trị $T(1, 1)$, $T(2, 1)$, $T(1, 2)$ và $T(2, 2)$ lần lượt đếm các cơ sở, các tập độc lập, các tập sinh và mọi tập con (@prop:ttp-counts). Đa thức đặc trưng và đa thức sắc độ là các giá trị của $T$ trên đường thẳng $y = 0$ (@prop:ttp-characteristic, @eq:ttp-chromatic), và $T(G; 2, 0)$ đếm các định hướng không chu trình (@prop:ttp-acyclic).
- Một bất biến Tutte-Grothendieck thỏa mãn bốn luật với các tham số $a$, $b$, $x_0$ và $y_0$ (@def:ttp-invariant). Mỗi bất biến như vậy được cho bởi một công thức theo $T$, và nếu $a$ và $b$ khả nghịch, thì nó bằng $a^{\lvert E \rvert - r} b^{r} T(x_0 / b, y_0 / a)$ (@thm:ttp-universal). Độ tin cậy của một mạng là một ví dụ (@prop:ttp-reliability).
- Cố định một thứ tự toàn phần trên $E$. Mỗi cơ sở $B$ có các phần tử hoạt động trong và các phần tử hoạt động ngoài (@def:ttp-activity), và $T$ là tổng của $x^{\lvert \operatorname{In}(B) \rvert} y^{\lvert \operatorname{Ex}(B) \rvert}$ theo các cơ sở (@thm:ttp-activities). Vậy các hệ số của $T$ là các số nguyên không âm đếm các cơ sở (@cor:ttp-coefficients).
- Số luồng khác không khắp nơi với giá trị trong một nhóm abel cấp $k$ là $(-1)^{\lvert E \rvert - r} T(G; 0, 1 - k)$, và số này chỉ phụ thuộc vào $k$ (@def:ttp-flow, @lem:ttp-all-flows, @thm:ttp-flows). Với một đồ thị phẳng đã vẽ và liên thông, số cách tô màu các mặt bằng $k$ màu là $k F(G, k)$ (@cor:ttp-faces). Mọi đa đồ thị không có cầu đều có một luồng khác không khắp nơi với giá trị trong một nhóm abel cấp $6$ (@thm:ttp-six-flows, chỉ phát biểu).
- Đa thức trọng số của một mã tuyến tính trên $\mathbb{F}_p$ là một giá trị của đa thức Tutte của matroid của mã đó (@thm:ttp-codes). Cùng với tính đối ngẫu, điều này cho đồng nhất thức MacWilliams (@cor:ttp-macwilliams).
- Ngoài một hypebol và tám điểm, việc tính giá trị của $T$ cho đồ thị là #P-khó. Đa thức Jones của các nút và mô hình Potts của vật lý có liên hệ với $T$ (@sec:ttp-frontier).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\tau(G)$ | số cây khung của một đa đồ thị $G$ | @sec:ttp-opening |
| $P(G, t)$ | đa thức sắc độ của $G$: số cách tô màu đúng bằng $t$ màu | @sec:ttp-opening |
| $T(M; x, y)$ | đa thức Tutte của một matroid $M$; $T(G; x, y)$ là $T(M(G); x, y)$ | @sec:ttp-rank-polynomial |
| $R(M; u, v)$ | đa thức sinh theo hạng $T(M; u + 1, v + 1)$ | @sec:ttp-rank-polynomial |
| $a(G)$ | số định hướng không chu trình của $G$ | @sec:ttp-values |
| $n$, $c$ | số đỉnh và số thành phần liên thông của $G$ | @sec:ttp-values |
| $a$, $b$, $x_0$, $y_0$ | bốn tham số của một bất biến Tutte-Grothendieck | @sec:ttp-universal |
| $\operatorname{Rel}(M; p)$ | độ tin cậy: xác suất để các phần tử còn tốt sinh ra $E$, khi mỗi phần tử còn tốt với xác suất $p$ | @sec:ttp-universal |
| $q$ | xác suất $1 - p$ để một phần tử bị hỏng | @sec:ttp-universal |
| $A_{>e}$, $A_{<e}$ | các phần tử của $A$ lớn hơn $e$, và các phần tử nhỏ hơn $e$ | @sec:ttp-activities |
| $C(f, B)$, $C^{*}(e, B)$ | mạch cơ bản của $f \notin B$ và đối mạch cơ bản của $e \in B$ | @sec:ttp-activities |
| $\operatorname{In}(B)$, $\operatorname{Ex}(B)$ | các phần tử hoạt động trong và các phần tử hoạt động ngoài của một cơ sở $B$ | @sec:ttp-activities |
| $t_{ij}$ | hệ số của $x^i y^j$ trong $T(M; x, y)$ | @sec:ttp-activities |
| $\Gamma$, $k$ | một nhóm abel hữu hạn và cấp của nó | @sec:ttp-flows |
| $F(G; \Gamma)$ | số $\Gamma$-luồng khác không khắp nơi trên $G$ | @sec:ttp-flows |
| $F(G, k)$ | đa thức luồng: $F(G; \Gamma)$ với một nhóm $\Gamma$ bất kỳ cấp $k$ | @sec:ttp-flows |
| $\operatorname{wt}(c)$ | trọng số của một vectơ: số tọa độ khác $0$ của nó | @sec:ttp-codes |
| $W_C(z)$ | đa thức trọng số của một mã tuyến tính $C$ | @sec:ttp-codes |
| $C^{\perp}$ | mã đối ngẫu của $C$ | @sec:ttp-codes |
| $M(C)$ | matroid $M[N]$ của các cột của một ma trận $N$ có các hàng lập thành một cơ sở của $C$ | @sec:ttp-codes |
