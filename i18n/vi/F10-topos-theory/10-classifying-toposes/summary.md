---
title: "Tóm tắt"
source: content/F10-topos-theory/10-classifying-toposes/summary.md
source_hash: "7b2ce088"
translator: agent
reviewed_by: ""
---

- Các tiền bó trên các tập hữu hạn phân loại các vật: các cấu xạ hình học vào $[\mathsf{FinSet}, \mathsf{Set}]$ tương ứng với các vật, và vật generic là phép bao hàm $U$ (@thm:clto-object-classifier). Điểm của một tập $X$ có ảnh ngược là “lấy giá trị tại $X$” với $X$ hữu hạn (@ex:clto-three).
- Một công thức hình học được dựng từ các công thức nguyên tử bằng các phép giao hữu hạn, các phép hợp tùy ý và $\exists$ (@def:clto-geometric-formula). Một lý thuyết hình học là một tập các dãy suy diễn giữa các công thức như vậy (@def:clto-geometric-theory). Các ảnh ngược giữ nghĩa của các công thức hình học và gửi mô hình đến mô hình (@prop:clto-inverse-image). Các mô hình trong $\mathsf{Set}$ đóng đối với các hợp định hướng (@lem:clto-directed-unions).
- Logic hình học có bảy nhóm quy tắc, và các phép suy dẫn có thể phân nhánh vô hạn. Các quy tắc là đúng đắn trong mỗi topos (@thm:clto-soundness). Mỗi công thức tương đương chứng minh được với một phép hợp của các công thức ở dạng chuẩn tắc chính quy (@lem:clto-normal-form, @ex:clto-normal-form).
- Phạm trù cú pháp có các vật là các công thức trong ngữ cảnh và các mũi tên là các công thức chứng minh được là hàm (@def:clto-syntactic-category). Nó có các giới hạn hữu hạn, các ảnh, các hợp và các phép hợp ổn định (@prop:clto-syntactic-structure).
- Tôpô cú pháp phủ một công thức bằng một họ mà các ảnh có phép hợp là công thức đó (@prop:clto-syntactic-topology). Các đồng cấu giữ nghĩa của các công thức hình học (@lem:clto-homomorphisms). Các mô hình trong $\mathcal{E}$ là các hàm tử khớp trái liên tục từ site cú pháp vào $\mathcal{E}$ (@thm:clto-models-functors).
- Các bó trên site cú pháp tạo thành topos phân loại, và hàm tử Yoneda là mô hình generic (@thm:clto-classifying-topos). Một dãy suy diễn chứng minh được khi và chỉ khi nó hằng đúng trong mô hình generic, và do đó trong mọi mô hình trong mọi topos (@thm:clto-completeness).
- Một lý thuyết đại số được phân loại bởi các tiền bó trên các đại số có trình bày hữu hạn của nó (@thm:clto-algebraic). Lý thuyết các vành địa phương được phân loại bởi topos Zariski (@thm:clto-local-rings), và các hàm liên tục trên một không gian tạo thành một vành địa phương trong các bó của nó (@ex:clto-continuous-functions). Mỗi topos Grothendieck phân loại một lý thuyết hình học nào đó (@thm:clto-every-topos).
- Một lý thuyết mạch lạc là đầy đủ đối với các mô hình của nó trong $\mathsf{Set}$ (@thm:clto-coherent-completeness). Một lý thuyết hình học thì không nhất thiết. Lý thuyết của một ánh xạ từ $\mathbb{N}$ lên $\mathbb{R}$ không có mô hình nào trong $\mathsf{Set}$. Topos phân loại của nó không tầm thường và không có điểm nào (@ex:clto-onto-reals, @prop:clto-onto-reals). Định lý Barr cho một phép phủ bởi một topos Boole (@thm:clto-barr).
- Hai lý thuyết là tương đương Morita khi các topos phân loại của chúng tương đương (@def:clto-morita). Topos Schanuel là topos các tác động liên tục của nhóm các hoán vị của $\mathbb{N}_{>0}$ (@prop:clto-schanuel-site), và nó phân loại các vật quyết định được vô hạn (@thm:clto-schanuel).
- Gói `examples/F10/theories` tính dạng chuẩn tắc của một công thức hình học và các hình vuông của các tập hữu hạn với các đơn ánh. Nó cũng đếm các mẫu của hai bộ đơn ánh, tức là các quỹ đạo của các hoán vị.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathbb{T}$ | một lý thuyết hình học | @sec:clto-theories |
| $\{\vec{x} . \varphi\}$ | một công thức trong ngữ cảnh | @sec:clto-theories |
| $[\![ \vec{x} . \varphi ]\!]_M$ | nghĩa của một công thức trong một mô hình $M$ | @sec:clto-theories |
| $\mathsf{Mod}_{\mathbb{T}}(\mathcal{E})$ | phạm trù các mô hình của $\mathbb{T}$ trong $\mathcal{E}$ | @sec:clto-theories |
| $\varphi \vdash_{\vec{x}} \psi$ | một dãy suy diễn trong ngữ cảnh $\vec{x}$ | @sec:clto-theories |
| $\mathcal{C}_{\mathbb{T}}$ | phạm trù cú pháp của $\mathbb{T}$ | @sec:clto-syntactic |
| $J_{\mathbb{T}}$ | tôpô cú pháp trên $\mathcal{C}_{\mathbb{T}}$ | @sec:clto-site |
| $\mathsf{Set}[\mathbb{T}]$ | topos phân loại của $\mathbb{T}$ | @sec:clto-classifying-topos |
| $G_{\mathbb{T}}$ | mô hình generic của $\mathbb{T}$ | @sec:clto-classifying-topos |
| $\mathbb{T}\text{-}\mathsf{mod}_{\mathrm{fp}}$ | các mô hình có trình bày hữu hạn của một lý thuyết đại số | @sec:clto-examples |
| $\mathbb{T}_{\mathcal{C}, J}$ | lý thuyết các hàm tử phẳng liên tục trên một site | @sec:clto-examples |
| $\mathcal{C}^{\mathrm{coh}}_{\mathbb{T}}$, $J^{\mathrm{coh}}_{\mathbb{T}}$ | site cú pháp mạch lạc | @sec:clto-points |
| $\mathbb{T}_\infty$ | lý thuyết các vật quyết định được vô hạn | @sec:clto-bridges |
| $M^{(c)}$ | các $c$-bộ đơn ánh của một mô hình $M$ | @sec:clto-bridges |
