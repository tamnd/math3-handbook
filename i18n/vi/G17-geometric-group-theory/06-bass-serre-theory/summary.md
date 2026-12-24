---
title: "Tóm tắt"
source: content/G17-geometric-group-theory/06-bass-serre-theory/summary.md
source_hash: "6b19ce60"
translator: agent
reviewed_by: ""
---

- Một nhóm là tự do khi và chỉ khi nó tác động tự do và không đảo cạnh lên một cây (@thm:bsth-free).
- Mỗi phần tử của một tích hỗn hợp có đúng một dạng chuẩn tắc (@thm:bsth-amalgam-normal), và các lớp kề của $A$, $B$ và $C$ tạo thành một cây (@thm:bsth-amalgam-tree).
- Trong một mở rộng HNN, một từ có chữ cái ổn định và bằng $1$ thì chứa một chỗ kẹp (@thm:bsth-britton). Vậy $BS(2, 3)$ không phải là nhóm Hopfian (@prop:bsth-not-hopfian), và nhóm người thắp đèn không có trình bày hữu hạn (@ex:bsth-lamplighter).
- Nhóm cơ bản của một đồ thị các nhóm tác động lên cây Bass-Serre (@thm:bsth-graph-tree). Mỗi tác động không đảo cạnh lên một cây đều xuất hiện theo cách này (@thm:bsth-structure).
- Một nhóm hữu hạn cố định một đỉnh (@prop:bsth-finite). Một nhóm con của một tích tự do là tích tự do của một nhóm tự do và của các liên hợp của các nhóm con của các nhân tử (@thm:bsth-kurosh).
- Nhóm $SL(2, \mathbb{Z})$ là tích hỗn hợp của $\mathbb{Z}/4$ và $\mathbb{Z}/6$ trên $\mathbb{Z}/2$ (@thm:bsth-sl2). Nhóm con hoán tử của nó là tự do hạng $2$ và có chỉ số $12$ (@cor:bsth-sl2-free).
- Một nhóm hữu hạn sinh có nhiều hơn một đầu khi và chỉ khi nó tách trên một nhóm hữu hạn (@thm:bsth-stallings). Nếu nó không xoắn và là tự do ảo, thì nó là tự do (@thm:bsth-virtually-free-torsion).
- Một nhóm có tính chất FA không tách và không có đồng cấu toàn ánh nào đến $\mathbb{Z}$ (@thm:bsth-fa). Nhóm $SL(3, \mathbb{Z})$ là một ví dụ (@thm:bsth-sl3).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $G \backslash T$ | đồ thị thương của cây $T$ | @sec:bsth-opening |
| $[v, w]$, $d(v, w)$ | đường đi rút gọn từ $v$ đến $w$ và độ dài của nó | @sec:bsth-opening |
| $A *_C B$ | tích hỗn hợp của $A$ và $B$ trên $C$ | @sec:bsth-amalgam |
| $A *_\varphi$ | mở rộng HNN của $A$ bởi $\varphi \colon C \to D$ | @sec:bsth-hnn |
| $(\mathcal{G}, Y)$ | một đồ thị các nhóm với đồ thị $Y$ | @sec:bsth-graphs |
| $\alpha_e$, $\omega_e$ | các ánh xạ từ $G_e$ đến các nhóm tại điểm đầu và tại điểm cuối của $e$ | @sec:bsth-graphs |
| $\pi_1(\mathcal{G}, Y_0)$ | nhóm cơ bản với cây tối đại $Y_0$ | @sec:bsth-graphs |
| $T(\mathcal{G})$ | cây Bass-Serre của $\mathcal{G}$ | @sec:bsth-graphs |
| $S$ | ma trận cấp $4$ trong $SL(2, \mathbb{Z})$ với các hàng $(0, -1)$ và $(1, 0)$ | @sec:bsth-modular |
