---
title: "Không gian CAT(0) và các nhóm tác động lên chúng"
source: content/G17-geometric-group-theory/09-cat-zero-spaces/index.md
source_hash: "7346a00e"
translator: agent
reviewed_by: ""
---

Lấy một tam giác có ba cạnh bằng nhau, và đi từ một đỉnh đến điểm giữa của cạnh đối diện. Trên một mặt cầu, đoạn đường này dài hơn so với trong tam giác phẳng có cùng ba cạnh. Trong một cây, nó ngắn hơn (@fig:catz-opening).

::: figure fig:catz-opening {fig=g17-catz-opening width=1.0}
Ba tam giác có ba cạnh bằng nhau (hàng trên), và tam giác trong mặt phẳng có cùng các cạnh đó (hàng dưới). Đường tô màu đi đến trung điểm $m$ của một cạnh. Trong một cây, với các cạnh dài $2$, độ dài của nó là $1$ thay vì $1.732$. Trên mặt cầu đơn vị, với các cạnh dài $\frac\pi2$, độ dài đó là $1.571$ thay vì $1.360$.
:::

Trong chương này, một không gian được gọi là CAT(0) nếu không có tam giác nào trong đó dày hơn tam giác phẳng có cùng ba cạnh. Điều kiện này chỉ dùng các khoảng cách, nên nó có nghĩa cả với các cây và các phức tạo bởi những đa giác. Một nhóm tác động lên một không gian như vậy thừa hưởng những tính chất mạnh. Các nhóm con hữu hạn có điểm bất động, các phần tử cấp vô hạn di chuyển dọc theo các đường thẳng, và các phần tử giao hoán với nhau tạo ra các mặt phẳng.

## Mục tiêu

Sau chương này, bạn có thể:

- quyết định trong các ví dụ xem một không gian có là CAT(0) hay không, bằng một bất đẳng thức cho các trung điểm;
- tìm tâm của một tập bị chặn và dùng nó để tìm các điểm bất động;
- kiểm tra một phức gồm các tam giác hoặc hình vuông bằng độ dài của các vòng trong các đồ thị liên kết (link) của nó;
- mô tả cách một phép đẳng cự di chuyển các điểm của một không gian CAT(0);
- nhận ra các không gian con phẳng từ các phần tử giao hoán với nhau;
- chứng tỏ rằng một nhóm không tác động một cách hình học lên không gian CAT(0) nào.

## Kiến thức cần có

Từ Chương 1 bạn cần không gian trắc địa (@def:wmet-geodesic-space), mêtric từ, và các nhóm Heisenberg và Baumslag-Solitar (@prop:wmet-heisenberg-centre, @prop:wmet-bs-normal). Từ Chương 2 bạn cần tác động hình học (@def:qiso-geometric-action), bổ đề Švarc-Milnor (@thm:qiso-svarc-milnor) và định lý cosin của mặt phẳng hyperbolic (@prop:qiso-hyperbolic). Mục 9.4 dùng không gian phủ (@thm:covr-universal), và Mục 9.7 dùng các nhóm abel hữu hạn sinh (@thm:fab-structure).

Mọi không gian đều khác rỗng. Một đường trắc địa là một ánh xạ đẳng cự $c \colon [0, L] \to X$, và $[x, y]$ là một đường trắc địa từ $x$ đến $y$, hoặc ảnh của nó. Điểm của $[x, y]$ cách $x$ một khoảng $t\,d(x, y)$ là điểm ở tỉ lệ $t$, và $t = \frac12$ cho trung điểm. Một đường trắc địa hai phía là một ánh xạ đẳng cự $c \colon \mathbb{R} \to X$. Ký hiệu $E^n$ là $\mathbb{R}^n$ với khoảng cách thông thường, và $|v|$ là độ dài của một vectơ. Ký hiệu $B(x, r)$ là một hình cầu đóng. Mọi tác động của nhóm đều là tác động bằng các phép đẳng cự.
