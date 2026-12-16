---
title: "Đồ thị chính quy mạnh và định lý tình bạn"
source: content/D3-graph-theory/11-strongly-regular/index.md
source_hash: "2634a786"
translator: agent
reviewed_by: ""
---

Trong một bữa tiệc, hai khách bất kỳ có đúng một người bạn chung. Khi đó có một khách là bạn của mọi người còn lại. Đây là định lý tình bạn của P. Erdős, A. Rényi và V. T. Sós [@erdos1966]. Chứng minh của nó dùng các trị riêng của ma trận kề. Các đồ thị trong chứng minh là chính quy mạnh: số đỉnh kề chung của hai đỉnh chỉ phụ thuộc vào việc hai đỉnh đó có kề nhau hay không. @fig:srg-opening cho thấy điều này với đồ thị Petersen.

::: figure fig:srg-opening {fig=d3-srg-opening width=0.45}
Đồ thị Petersen. Hai đỉnh kề nhau $u$ và $v$ không có đỉnh kề chung nào. Hai đỉnh không kề nhau $x$ và $y$ có đúng một đỉnh kề chung, là đỉnh $w$. Mọi cặp đỉnh đều giống một trong hai cặp này.
:::

Các trị riêng của một đồ thị chính quy mạnh suy ra từ bốn tham số, và các bội của chúng phải là số nguyên. Điều kiện này loại bỏ nhiều bộ tham số. Chương này dùng nó ba lần: cho các đồ thị Paley, cho các đồ thị Moore có đường kính 2, và cho định lý tình bạn.

## Mục tiêu

Học xong chương này, bạn có thể:

- kiểm tra một đồ thị có chính quy mạnh hay không, và dùng hệ thức giữa các tham số của nó;
- tìm các trị riêng của một đồ thị chính quy mạnh và các bội của chúng từ các tham số;
- loại bỏ các bộ tham số bằng các điều kiện nguyên;
- dựng các đồ thị Paley và chứng minh rằng chúng chính quy mạnh;
- chứng minh định lý của Hoffman và Singleton về các đồ thị Moore có đường kính 2;
- chứng minh định lý tình bạn.

## Kiến thức cần có

Từ F1 bạn cần [[congruence|đồng dư]] modulo một [[prime]] (@def:congruence), bổ đề Euclid (@thm:euclid-lemma) và phần tử nghịch đảo (@prop:inverse-mod-n). Từ A1 bạn cần [[adjacency-matrix]] cùng với hành trình (@thm:walks) và [[eigenvalue|trị riêng]] của ma trận đối xứng (@thm:spectral-real). Từ D1 bạn cần [[regular-graph|đồ thị chính quy]], [[complement-graph|đồ thị bù]], [[petersen-graph|đồ thị Petersen]] (@def:graph-petersen) và [[graph-distance|khoảng cách]] (@def:graph-distance). Từ tập này bạn cần chu vi vòng (@def:vcol-girth), đồ thị đường (@def:ecol-line-graph) và Chương 10 về phổ (@def:gmx-spectrum, @prop:gmx-perron-graph).

Các chữ $\lambda$ và $\mu$ giữ nguyên nghĩa của chúng từ Chương 10, nên ta viết các tham số của một đồ thị chính quy mạnh là $(n, k, a, c)$. $J$ là ma trận có mọi phần tử bằng 1, và $\mathbf 1$ là vectơ có mọi phần tử bằng 1.
