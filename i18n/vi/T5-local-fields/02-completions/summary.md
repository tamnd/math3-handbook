---
title: "Tóm tắt"
source: content/T5-local-fields/02-completions/summary.md
source_hash: "7dca480f"
translator: agent
reviewed_by: ""
---

- Bổ sung đầy đủ của một trường với giá trị tuyệt đối phi Archimedes có cùng nhóm giá trị và cùng trường thặng dư (@prop:lcmp-invariants). Một phép nhúng vào một trường đầy đủ bảo toàn giá trị tuyệt đối thì thác triển được theo đúng một cách (@prop:lcmp-extension), nên một trường đầy đủ có một trường con trù mật là bổ sung đầy đủ của trường con đó (@cor:lcmp-recognize).
- Trong một trường đầy đủ với giá trị tuyệt đối phi Archimedes, một chuỗi hội tụ khi và chỉ khi các số hạng của nó tiến tới 0. Thứ tự các số hạng không quan trọng (@prop:lcmp-series), và một chuỗi kép có thể được cộng theo hàng hoặc theo cột nếu với mỗi $\varepsilon > 0$, chỉ có hữu hạn số hạng lớn hơn $\varepsilon$ (@lem:lcmp-double-series).
- Mỗi phần tử của một trường đầy đủ có định giá rời rạc là một chuỗi $\sum s_i\pi^i$ với các chữ số $s_i$ lấy từ một hệ đại diện, theo đúng một cách (@thm:lcmp-expansion). Vành $\mathcal{O}_K$ là giới hạn ngược của các vành $\mathcal{O}_K/\pi^n$ (@prop:lcmp-limit).
- $k((t))$ là bổ sung đầy đủ của $k(t)$ tại $t$ (@prop:lcmp-laurent-field). Một chuỗi là một hàm hữu tỉ khi và chỉ khi các hệ số của nó thỏa mãn một hệ thức truy hồi tuyến tính kể từ một vị trí nào đó, và với $k$ hữu hạn, khi và chỉ khi các hệ số tuần hoàn kể từ một vị trí nào đó (@prop:lcmp-rational).
- Một trường với giá trị tuyệt đối phi Archimedes không tầm thường là compact địa phương khi và chỉ khi nó đầy đủ, có định giá rời rạc và trường thặng dư hữu hạn (@thm:lcmp-locally-compact). Đó là các trường địa phương. Trong các trường này, một hệ phương trình có nghiệm nguyên nếu nó có một nghiệm modulo mỗi $\pi^n$ (@cor:lcmp-congruences).
- $K^\times \cong \mathbb{Z} \times U_K$, và với một trường địa phương, $U_K$ là compact và mở (@prop:lcmp-units). Các nhóm con đóng có chỉ số hữu hạn là các nhóm con mở (@lem:lcmp-open-subgroups).
- Với một mở rộng bậc $n$, ta có $ef \leq n$ (@lem:lcmp-ef-bound). Các bổ sung đầy đủ của một trường toàn cục tại các chỗ phi Archimedes của nó là các trường địa phương (@prop:lcmp-global).
- Bước $w \mapsto w(2 - uw)$ nhân đôi số chữ số đúng của $u^{-1}$ (@alg:lcmp-inverse).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\hat K$ | bổ sung đầy đủ của trường $K$ | @sec:lcmp-completion |
| $K_v$ | bổ sung đầy đủ của $K$ tại chỗ $v$ | @sec:lcmp-completion |
| $\lvert K^\times \rvert$ | nhóm giá trị của $K$, một nhóm các số thực dương | @sec:lcmp-completion |
| $\sum_{i \geq m} s_i\pi^i$ | khai triển theo một phần tử đơn trị hóa với các chữ số lấy từ một hệ đại diện | @sec:lcmp-expansion |
| $k((t))$ | trường các chuỗi Laurent hình thức trên $k$ | @sec:lcmp-laurent |
| $\lvert x \rvert_K$ | giá trị tuyệt đối chuẩn hóa của trường địa phương $K$ | @sec:lcmp-local-fields |
| $U_K$ | nhóm các phần tử khả nghịch của vành các số nguyên của $K$ | @sec:lcmp-units |
| $U_K^{(n)}$ | nhóm các phần tử khả nghịch bằng 1 modulo lũy thừa bậc $n$ của một phần tử đơn trị hóa | @sec:lcmp-units |
