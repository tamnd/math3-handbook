---
title: Tóm tắt
source: content/F6-category-theory/02-functors/summary.md
source_hash: "d3a1fd5c"
translator: agent
reviewed_by: ""
---

- Một hàm tử $F \colon \mathcal{C} \to \mathcal{D}$ biến vật thành vật và cấu xạ thành cấu xạ, và giữ nguyên nguồn, đích, cấu xạ đồng nhất và cấu xạ hợp thành (@def:fnt-functor). Các hàm tử quên, các hàm tử tự do, phép abel hóa, các thành phần liên thông đường $\pi_0$, tập lũy thừa và các ánh xạ đơn điệu là các hàm tử. Một hàm tử biến đẳng cấu thành đẳng cấu (@prop:fnt-preserves-iso), và đây là một cách kiểm tra rằng hai vật không đẳng cấu.
- Một hàm tử phản biến đảo ngược các mũi tên; nó là một hàm tử đi từ $\mathcal{C}^{\mathrm{op}}$ (@def:fnt-contravariant). Không gian đối ngẫu $V^{*}$ cùng với ánh xạ đối ngẫu $T'$, nghịch ảnh của các tập con, các tập mở của một không gian và vành $C(X, \mathbb{R})$ là phản biến. Mỗi vật cho một hàm tử Hom hiệp biến và một hàm tử Hom phản biến (@def:fnt-hom-functors).
- Một hàm tử là trung thành khi nó đơn ánh trên mỗi tập hom, là đầy khi nó toàn ánh trên mỗi tập hom, và là đầy đủ và trung thành khi nó có cả hai tính chất (@def:fnt-full-faithful). Một phạm trù cụ thể có một hàm tử trung thành đến $\mathsf{Set}$ (@def:fnt-concrete). Hàm tử $\mathrm{Mat}_K \to \mathsf{Vect}_K$ là đầy đủ và trung thành (@prop:fnt-mat-vect).
- Một hàm tử $\mathsf{B}G \to \mathsf{Set}$ là một tác động của $G$ lên một tập (@prop:fnt-actions), và một hàm tử đến $\mathsf{Vect}_K$ là một biểu diễn. Một hàm tử từ một phạm trù nhỏ là một biểu đồ có hình dạng đó (@ex:fnt-diagrams).
- Một phép biến đổi tự nhiên $\alpha \colon F \Rightarrow G$ là một họ cấu xạ $\alpha_X \colon F(X) \to G(X)$ sao cho các hình vuông của nó giao hoán (@def:fnt-natural). Các ánh xạ thương $G \to G/G'$, các ánh xạ $V \to V^{**}$ (@thm:fnt-double-dual) và định thức (@prop:fnt-determinant) là tự nhiên. Trên $\mathbb{Q}$, không có họ đẳng cấu $V \to V^{*}$ nào là tự nhiên (@thm:fnt-no-natural-dual).
- Một phép biến đổi tự nhiên là một đẳng cấu tự nhiên khi và chỉ khi mỗi thành phần của nó là một đẳng cấu (@thm:fnt-componentwise-iso).
- Các hàm tử từ một phạm trù nhỏ $\mathcal{C}$ đến $\mathcal{D}$ và các phép biến đổi tự nhiên tạo thành phạm trù hàm tử $[\mathcal{C}, \mathcal{D}]$, với $\mathcal{D}$ nhỏ địa phương (@def:fnt-functor-category). Các $G$-tập là $[\mathsf{B}G, \mathsf{Set}]$.
- Các phép biến đổi tự nhiên còn hợp thành được theo chiều ngang, $\beta \ast \alpha$ (@def:fnt-horizontal), và hai cách hợp thành thỏa mãn luật hoán đổi (@thm:fnt-interchange).
- Các phạm trù nhỏ và các hàm tử tạo thành phạm trù $\mathsf{Cat}$. Một hàm tử hai biến là một hàm tử trên một phạm trù tích, và nó được xác định bởi các hàm tử riêng phần của nó khi các hàm tử này giao hoán với nhau (@thm:fnt-bifunctor). Các tập hom tạo thành một hàm tử $\mathcal{C}^{\mathrm{op}} \times \mathcal{C} \to \mathsf{Set}$ (@ex:fnt-hom-bifunctor).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\pi_0(X)$ | tập các thành phần liên thông đường của một không gian $X$ | @sec:fnt-functors |
| $\mathcal{P}(X)$ | tập lũy thừa của một tập, tức là tập các tập con của nó | @sec:fnt-functors |
| $V^{*}$ | không gian đối ngẫu của một không gian vectơ | @sec:fnt-contravariant |
| $T'$ | ánh xạ đối ngẫu của một ánh xạ tuyến tính | @sec:fnt-contravariant |
| $C(X, \mathbb{R})$ | vành các hàm thực liên tục trên một không gian $X$ | @sec:fnt-contravariant |
| $F \Rightarrow G$ | một phép biến đổi tự nhiên từ một hàm tử $F$ đến một hàm tử $G$ | @sec:fnt-natural |
| $[\mathcal{C}, \mathcal{D}]$ | phạm trù hàm tử của hai phạm trù $\mathcal{C}$ và $\mathcal{D}$, với các hàm tử từ $\mathcal{C}$ đến $\mathcal{D}$ làm vật | @sec:fnt-functor-categories |
| $\beta \ast \alpha$ | cái hợp thành ngang của hai phép biến đổi tự nhiên | @sec:fnt-functor-categories |
| $\mathsf{Cat}$ | phạm trù các phạm trù nhỏ và các hàm tử | @sec:fnt-cat |
