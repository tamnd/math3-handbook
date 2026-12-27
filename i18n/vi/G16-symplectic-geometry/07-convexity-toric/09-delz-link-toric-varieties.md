---
title: "Mối liên hệ với hình học đại số"
source: content/G16-symplectic-geometry/07-convexity-toric/09-delz-link-toric-varieties.md
source_hash: "b4d80771"
translator: agent
reviewed_by: ""
---

## Quạt và đa diện {#sec:delz-link-fans}

Mục này nhìn trước đến cuốn G39 dự kiến, và không mục nào sau đó của cuốn này dùng nó. Các nhà hình học đại số dựng cùng các đa tạp này từ một đối tượng khác. Với mỗi mặt của một đa diện Delzant $\Delta$, lấy nón được sinh bởi các pháp tuyến trong của các mặt đối chiều một đi qua mặt này. Các nón này khớp với nhau thành *quạt pháp tuyến* của $\Delta$ (@fig:delz-fan). Trong mặt phẳng, quạt gồm gốc tọa độ, các tia của các $\nu_i$ và các miền góc giữa các tia kề nhau.

::: figure fig:delz-fan {fig=g16-delz-fan width=0.95}
(a) Một hình thang với bốn pháp tuyến trong của nó. (b) Quạt của nó. Mỗi đỉnh của hình thang cho một miền góc giữa hai tia. (c) Một hình thang dài hơn có cùng quạt đó.
:::

Từ một quạt, ta dán được một đa tạp phức, gọi là *đa tạp đại số toric* của quạt. Với mỗi đỉnh có một bản sao của $\mathbb{C}^n$, và các phép đổi tọa độ là các đơn thức với số mũ nguyên. Hai cách dựng được so sánh như sau.

| | Delzant | Đa tạp đại số toric |
| --- | --- | --- |
| Đầu vào | đa diện $\Delta$ | quạt |
| Nhóm | $T^n$ | $(\mathbb{C} \setminus \{0\})^n$ |
| Cách dựng | mức $Z$ chia cho $N$ | một tập con mở của $\mathbb{C}^d$ chia cho phức hóa của $N$ |
| Các bản đồ | $B_v \subseteq \mathbb{C}^n$ với $\omega_0$ | $\mathbb{C}^n$ với cấu trúc phức của nó |
| Điều kiện tại một đỉnh | các $\nu_i$ là một cơ sở của $\mathbb{Z}^n$ | như bên trái, với một đa tạp đại số trơn |
| Kết quả | dạng symplectic, ánh xạ mômen | cấu trúc phức |

Quạt chứa các hướng của các mặt bên nhưng không chứa các số $c_i$. Vậy nó không biết kích thước của đa diện. Các kích thước là diện tích của các mặt cầu phía trên các cạnh, và chúng là dữ liệu của dạng symplectic.
