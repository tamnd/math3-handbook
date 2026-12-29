---
title: "Tóm tắt"
source: content/F10-topos-theory/08-lawvere-tierney/summary.md
source_hash: "1aef8356"
translator: agent
reviewed_by: ""
---

- Một toán tử $j$ trên $\Omega$ bảo toàn $\top$, lũy đẳng và bảo toàn $\wedge$ (@def:lawt-topology). Các toán tử, các toán tử bao đóng phổ dụng và các vật con của các giá trị chân lý trù mật là cùng một dữ liệu (@thm:lawt-closure).
- Trên $\mathsf{PSh}(\mathcal{C})$, các toán tử là các tôpô Grothendieck trên $\mathcal{C}$, và các giá trị chân lý trù mật tại $c$ là các sàng phủ (@thm:lawt-grothendieck). Các đồ thị có bốn toán tử (@ex:lawt-graph-operators).
- Một vật là một $j$-bó nếu mỗi ánh xạ đi từ một phần trù mật mở rộng được theo đúng một cách (@def:lawt-sheaf). Nó tách khi và chỉ khi đường chéo của nó đóng (@prop:lawt-separated). Vật $\Omega_j$ là một bó phân loại các vật con đóng (@prop:lawt-closed-classifier).
- Bó liên kết là thương theo đường chéo đóng, rồi lấy bao đóng bên trong một bó. Nó là một liên hợp trái bảo toàn các giới hạn hữu hạn (@thm:lawt-associated-sheaf).
- Các $j$-bó tạo thành một topos (@thm:lawt-sheaf-topos). Mỗi phép nhúng hình học là phép bao hàm của các bó đối với đúng một toán tử (@thm:lawt-embedding), nên các topos Grothendieck là các topos con của các topos tiền bó (@cor:lawt-subtoposes-presheaves).
- Một cấu xạ hình học là một phép toàn ánh khi và chỉ khi toán tử của nó là $1_\Omega$ (@prop:lawt-surjection). Mỗi cấu xạ hình học là một phép toàn ánh theo sau bởi một phép nhúng, và phép phân tích này duy nhất sai khác tương đương (@thm:lawt-factorization).
- Các bó đối với $\neg\neg$ tạo thành một topos Boole (@thm:lawt-double-negation), topos con trù mật nhỏ nhất (@prop:lawt-dense). Trên một tập sắp thứ tự bộ phận, $\neg\neg$ là tôpô trù mật.
- Mỗi vật dưới cuối $u$ cho một topos con mở và một topos con đóng, chúng giao nhau tại topos con tầm thường và có hợp là toàn bộ topos (@prop:lawt-open-closed). Với một tập sắp thứ tự bộ phận hữu hạn, các topos con là các tập con (@cor:lawt-finite-poset). Các bó đối với $\neg\neg$ trên đường thẳng tạo thành một topos không tầm thường và không có điểm nào (@ex:lawt-no-point).
- Gói `examples/F10/operators` tìm mọi toán tử trên một phạm trù hữu hạn, so sánh chúng với các tôpô, và tính các bao đóng và các bó liên kết.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\overline{A}$ | bao đóng của một vật con $A$ đối với một toán tử | @sec:lawt-operators |
| $\Omega_j$ | vật phân loại các vật con đóng, bộ cân bằng của $j$ và $1_\Omega$ | @sec:lawt-sheaves |
| $\mathsf{Sh}_j(\mathcal{E})$ | các $j$-bó của một topos $\mathcal{E}$ | @sec:lawt-sheaves |
| $j_f$ | toán tử của một cấu xạ hình học $f$ | @sec:lawt-sheaf-topos |
| $\neg\neg$ | tôpô phủ định kép | @sec:lawt-double-negation |
| $u \Rightarrow {-}$ | toán tử của topos con mở của $u$ | @sec:lawt-subtoposes |
| $u \vee {-}$ | toán tử của topos con đóng của $u$ | @sec:lawt-subtoposes |
