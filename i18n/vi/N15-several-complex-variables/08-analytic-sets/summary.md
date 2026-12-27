---
title: "Tóm tắt"
source: content/N15-several-complex-variables/08-analytic-sets/summary.md
source_hash: "74dc9970"
translator: agent
reviewed_by: ""
---

- Mầm của các tập giải tích và iđêan các mầm tương ứng với nhau (@lem:aset-dictionary). Một mầm bất khả quy khi và chỉ khi iđêan của nó là nguyên tố, và mỗi mầm là hợp của hữu hạn mầm bất khả quy theo đúng một cách (@prop:aset-components).
- Iđêan của tập các không điểm của một hàm được sinh bởi tích các nhân tử bất khả quy khác nhau của hàm đó, và các điểm chính quy là trù mật (@thm:aset-hypersurface).
- Một ánh xạ chỉnh hình đơn ánh từ một tập mở của $\mathbb{C}^n$ vào $\mathbb{C}^n$ là song chỉnh hình lên ảnh của nó (@thm:aset-injective).
- Trên một đa đĩa trong $\mathbb{C}^d$, một mầm bất khả quy là một phủ riêng $k$ tờ tại những nơi mà $\delta \ne 0$. Phần này liên thông và trù mật (@thm:aset-parametrization).
- Nếu $f$ bằng $0$ trên các không điểm chung của một iđêan các mầm, thì một lũy thừa $f^N$ thuộc iđêan đó (@thm:aset-nullstellensatz).
- Chiều Krull, số tọa độ tự do, số chiều lớn nhất của các điểm chính quy ở gần và số ít nhất các phương trình cắt bằng nhau (@thm:aset-dimension). Mỗi phương trình làm giảm số chiều nhiều nhất 1 (@cor:aset-cut).
- Các thành phần toàn cục là các bao đóng của các phần liên thông của tập các điểm chính quy, và họ các thành phần này hữu hạn địa phương (@thm:aset-global-components). Một tập giải tích compact trong $\mathbb{C}^n$ là hữu hạn (@prop:aset-compact).
- Các hàm chỉnh hình bị chặn thác triển được qua các tập giải tích có số chiều nhiều nhất là $n - 1$, còn mọi hàm chỉnh hình thác triển được qua các tập giải tích có số chiều nhiều nhất là $n - 2$ (@thm:aset-riemann).
- Ảnh qua các ánh xạ hữu hạn là giải tích (@thm:aset-finite), và mỗi tập giải tích trong $\mathbb{P}^n$ được cho bởi các đa thức thuần nhất (@thm:aset-chow). Hai định lý được phát biểu không kèm chứng minh: @thm:aset-remmert-stein và @thm:aset-remmert.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{I}(A_x)$ | iđêan các mầm tại $x$ bằng $0$ trên $A$ ở gần $x$ | @sec:aset-definition |
| $\mathcal{V}(I)$ | mầm của tập các không điểm chung của iđêan $I$ | @sec:aset-definition |
| $\operatorname{Reg} A$ | tập các điểm chính quy của $A$ | @sec:aset-definition |
| $\operatorname{Sing} A$ | tập các điểm kỳ dị của $A$ | @sec:aset-definition |
| $\delta$ | biệt thức của đa thức $W_{d + 1}$, một hàm của $z'$ | @sec:aset-parametrization |
| $A_\delta$ | phần của $A \cap P$ trên các điểm với $\delta(z') \ne 0$ | @sec:aset-parametrization |
| $\dim_x A$ | số chiều của $A$ tại $x$ | @sec:aset-dimension |
| $C(V)$ | nón trong $\mathbb{C}^{n + 1} \setminus \{0\}$ của một tập $V \subseteq \mathbb{P}^n$ | @sec:aset-chow |
