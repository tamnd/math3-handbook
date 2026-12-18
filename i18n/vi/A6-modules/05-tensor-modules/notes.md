---
title: Ghi chú
source: content/A6-modules/05-tensor-modules/notes.md
source_hash: "71cb023d"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1844, Grassmann xây dựng một phép tính cho các đại lượng nhiều chiều, với các tích cộng tính theo từng nhân tử [@grassmann1844]. Tích ngoài của ông là tích ngoài của A2, và các tích của ông là một dạng sơ khai của đại số đa tuyến tính. Tích tensor của các môđun ra đời muộn hơn nhiều. Năm 1938, Whitney định nghĩa tích tensor của hai nhóm abel như một thương của nhóm abel tự do trên các cặp theo các quan hệ cộng tính [@whitney1938]. Đây là cách dựng của @def:tnsm-tensor-product trên $\mathbb{Z}$, và ông nghiên cứu các tích này trong khung cảnh của @sec:tnsm-over-z. Các tác giả sau đó thực hiện cách dựng này cho môđun trên mọi vành, với tính chất phổ dụng làm công cụ chính, và đó là dạng mà các giáo trình như [@lang2002] và [@dummitfoote2004] trình bày.

## Đi tiếp từ đây

Chương 6 chứng minh rằng phép lấy tích tensor là liên hợp trái của Hom, điều này cho một chứng minh thứ hai của @thm:tnsm-right-exact và của @prop:tnsm-direct-sums. Chương 7 nghiên cứu các môđun phẳng, tức là các môđun $N$ mà $- \otimes_R N$ biến đơn ánh thành đơn ánh. Chương này cũng nghiên cứu các môđun nội xạ, mà trên $\mathbb{Z}$ chính là các nhóm chia được của @sec:tnsm-over-z. Mục cuối của chương này nối đại số $K \otimes_k K$ với các mở rộng tách được và các mở rộng Galois của A5. A7 dùng phép đổi vành cơ sở dọc theo $R \to S^{-1}R$ cho phép địa phương hóa, và dọc theo $R \to R/\mathfrak{m}$ để đưa các câu hỏi về một môđun về đại số tuyến tính.

Trong Mathlib [@mathlib2026], `TensorProduct R M N`, viết là `M ⊗[R] N`, là tích tensor của @def:tnsm-tensor-product, với các tensor thuần `m ⊗ₜ n`. Nó đòi hỏi một vành giao hoán $R$, nên các ánh xạ cân bằng của một vành không giao hoán không có đối tượng tương ứng ở đó. `TensorProduct.lift` là ánh xạ của @thm:tnsm-universal, `TensorProduct.lid` là @prop:tnsm-unit, `TensorProduct.quotTensorEquivQuotSMul` là @thm:tnsm-quotient, `rTensor_exact` và `lTensor_exact` là @thm:tnsm-right-exact, và `TensorProduct.directSum` là @prop:tnsm-direct-sums. `LinearMap.baseChange` là phép đổi vành cơ sở của một ánh xạ trong @def:tnsm-extension-of-scalars, và `Algebra.TensorProduct` chứa phép nhân của @thm:tnsm-algebra, với `Algebra.TensorProduct.includeLeft` cho ánh xạ $a \mapsto a \otimes 1$. @thm:tnsm-fields không có trong Mathlib ở dạng này.

## Sách khác

[@dummitfoote2004, Section 10.4] dựng tích tensor của các môđun trên mọi vành, với ánh xạ cân bằng, song môđun và nhiều ví dụ trên $\mathbb{Z}$, và [@dummitfoote2004, Section 11.5] trình bày các đại số tensor. [@lang2002, Chapter XVI] trình bày tích tensor trên một vành giao hoán, các môđun phẳng và tích tensor của các đại số. [@lam1999, Section 4] nghiên cứu các môđun phẳng, chủ đề của @exr:tnsm-lam1999, với nhiều ví dụ.
