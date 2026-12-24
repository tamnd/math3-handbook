---
title: Tóm tắt
source: content/F6-category-theory/06-adjunctions/summary.md
source_hash: "9122e3a3"
translator: agent
reviewed_by: ""
---

- Nhóm tự do trên $S$ được đặc trưng bởi một song ánh giữa các đồng cấu $F(S) \to G$ và các ánh xạ $S \to U(G)$, tự nhiên theo $S$ và $G$ (@prop:adj-free-group). Nhóm abel tự do, môđun tự do và vành đa thức có cùng dạng (@ex:adj-free-three).
- Một phép liên hợp $F \dashv G$ là một song ánh $\mathcal{D}(F(X), Y) \cong \mathcal{C}(X, G(Y))$, tự nhiên theo $X$ và $Y$ (@def:adj-adjunction). $F$ là liên hợp trái và $G$ là liên hợp phải.
- Đơn vị $\eta \colon 1 \Rightarrow G F$ và đối đơn vị $\varepsilon \colon F G \Rightarrow 1$ thỏa mãn các đẳng thức tam giác, và một cặp như vậy xác định phép liên hợp (@thm:adj-unit-counit). Một liên hợp trái tồn tại khi và chỉ khi mỗi vật có một mũi tên phổ dụng đến $G$ (@thm:adj-universal-arrows).
- Abel hóa, vành nhóm, các không gian rời rạc và thô, đối tích và tích, lũy thừa, cùng ảnh và nghịch ảnh của các tập con đều là các liên hợp (@prop:adj-abelianization, @prop:adj-discrete-indiscrete, @prop:adj-exponential).
- Một phạm trù con phản xạ là một phạm trù con đầy mà phép bao hàm của nó có một liên hợp trái (@def:adj-reflective). Một liên hợp phải là đầy đủ và trung thành khi và chỉ khi đối đơn vị là một đẳng cấu (@thm:adj-reflective). Các nhóm abel, các nhóm không xoắn, các không gian Hausdorff và các không gian Hausdorff compact là phản xạ (@prop:adj-hausdorff, @prop:adj-stone-cech), nhưng các trường không phản xạ trong các vành giao hoán.
- Các liên hợp là duy nhất sai khác một đẳng cấu tự nhiên duy nhất (@thm:adj-unique), và các phép liên hợp hợp thành được (@prop:adj-compose). Các liên hợp phải bảo toàn giới hạn và các liên hợp trái bảo toàn đối giới hạn (@thm:adj-preserves-limits). Vì vậy hàm tử quên $\mathsf{Grp} \to \mathsf{Set}$ không có liên hợp phải, và hàm tử nhóm tự do không có liên hợp trái.
- Một liên thông Galois là một phép liên hợp giữa các tập sắp thứ tự bộ phận (@def:adj-galois). Toán tử bao đóng $g \circ f$ của nó có các phần tử đóng, và chúng tương ứng với các phần tử đóng ở phía bên kia (@prop:adj-galois-closure). Giữa các dàn đầy đủ, một ánh xạ đơn điệu có một liên hợp dưới khi và chỉ khi nó bảo toàn mọi cận dưới lớn nhất (@prop:adj-galois-meets). Hàm phần nguyên, ảnh của các tập con và bao đóng Kuratowski là các ví dụ.
- Mọi tương đương đều là một phần của một tương đương liên hợp (@thm:adj-adjoint-equivalence), và mọi phép liên hợp thu hẹp thành một tương đương giữa các vật mà tại đó đơn vị và đối đơn vị là đẳng cấu (@prop:adj-fixed). Mở rộng vô hướng là liên hợp trái của thu hẹp vô hướng.
- Gói `galois` tính liên hợp dưới và liên hợp trên của một ánh xạ đơn điệu giữa các tập sắp thứ tự bộ phận hữu hạn (@alg:adj-galois) và các phần tử đóng của một liên thông Galois. Nó cũng kiểm tra các đẳng thức tam giác của một phép liên hợp giữa các phạm trù hữu hạn (@alg:adj-triangles).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $F \dashv G$ | $F$ là liên hợp trái của $G$ | @sec:adj-definition |
| $\eta$ | đơn vị của một phép liên hợp, một phép biến đổi tự nhiên từ hàm tử đồng nhất đến $G F$ | @sec:adj-definition |
| $\varepsilon$ | đối đơn vị của một phép liên hợp, một phép biến đổi tự nhiên từ $F G$ đến hàm tử đồng nhất | @sec:adj-definition |
| $G^{\mathrm{ab}}$ | abel hóa của một nhóm $G$, thương của nó theo nhóm con hoán tử | @sec:adj-gallery |
| $\mathbb{Z}[G]$ | vành nhóm của một nhóm $G$ | @sec:adj-gallery |
| $R^{\times}$ | nhóm các phần tử khả nghịch của một vành $R$ | @sec:adj-gallery |
| $\Delta$ | hàm tử đường chéo từ một phạm trù đến tích của nó với chính nó | @sec:adj-gallery |
| $Z^Y$ | tập các ánh xạ từ $Y$ đến $Z$ | @sec:adj-gallery |
| $f_\ast$ | ảnh trực tiếp của các tập con qua một ánh xạ $f$ | @sec:adj-gallery |
| $f^\ast$ | nghịch ảnh của các tập con qua một ánh xạ $f$ | @sec:adj-gallery |
| $\forall_f$ | liên hợp phải của nghịch ảnh, tập các điểm có cả thớ nằm trong một tập con | @sec:adj-gallery |
| $\beta X$ | compact hóa Stone-Čech của một không gian $X$ | @sec:adj-reflective |
| $\lfloor r \rfloor$ | phần nguyên của một số thực $r$, số nguyên lớn nhất không vượt quá $r$ | @sec:adj-galois |
