---
title: "Ghi chú"
source: content/G7-algebraic-varieties/04-dimension-of-varieties/notes.md
source_hash: "8d4b3a55"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1882 Leopold Kronecker sắp xếp các nghiệm của một hệ phương trình theo số các tham số tự do của chúng, bằng phương pháp khử của ông [@kronecker1882]. Trong cùng công trình đó ông chứng minh một định lý mà trong ngôn ngữ hiện đại nói rằng $n + 1$ siêu mặt là đủ cho mọi tập đại số trong $\mathbb{P}^n$ [@hartshornepolini2021]. Định nghĩa bằng các xích iđêan nguyên tố là của Wolfgang Krull. Ông chứng minh định lý iđêan chính vào năm 1928 [@krull1928b]. Trong hình học đó là @thm:vdim-hypersurface.

Claude Chevalley định nghĩa các tập xây dựng được và chứng minh trong xêmina của Henri Cartan vào năm 1955 rằng ảnh của một tập xây dựng được là xây dựng được [@chevalley1955]. Đây là @prop:vdim-image. Serge Lang và André Weil ước lượng số các điểm của một đa tạp trên một trường hữu hạn vào năm 1954 [@langweil1954]. David Eisenbud và Graham Evans chứng minh vào năm 1973 rằng $n$ siêu mặt là đủ cho mọi tập đại số trong không gian $n$ chiều [@eisenbudevans1973]. @exr:vdim-n-hypersurfaces cho chứng minh với $\mathbb{P}^n$.

## Đi tiếp từ đây

Chương 5 so sánh số chiều của một đa tạp với số chiều của các không gian tiếp xúc của nó, và nó dùng @thm:vdim-hypersurface-model. Chương 7 định nghĩa bậc của một đa tạp xạ ảnh và tính bậc của các thành phần của một thiết diện bởi một siêu mặt. Chương 10 dùng @thm:vdim-fibres và @thm:vdim-irreducible cho các không gian con tuyến tính, và nó cho thấy mọi mặt bậc ba đều chứa một đường thẳng. Chương 11 bắt đầu từ một đường thẳng như vậy và tìm cả $27$ đường thẳng của một mặt bậc ba trơn. A7 có phần đại số đứng sau chương này: @thm:nlst-dimension cho các xích và @thm:kpit-height cho nhiều phương trình.

Với các lược đồ định nghĩa của một cấu xạ hữu hạn vẫn như vậy, với phổ của một vành ở vị trí của một đa tạp afin. Ở đó một cấu xạ riêng có các thớ hữu hạn là hữu hạn, và @prop:vdim-finite-fibres là một trường hợp đặc biệt.

Trong Mathlib [@mathlib2026] `topologicalKrullDim` là số chiều của một không gian tôpô theo các xích gồm các tập con đóng bất khả quy. Số chiều của một vành đa thức trên một vành Noether là `MvPolynomial.ringKrullDim_of_isNoetherianRing`, và định lý iđêan chính là `Ideal.height_le_one_of_isPrincipal_of_mem_minimalPrimes`.

## Sách khác

Shafarevich trình bày các cấu xạ hữu hạn và số chiều trong Chương I, Mục 5 và 6 [@shafarevich2013]. Harris có nhiều ví dụ trong các Bài giảng 11 và 12, trong đó có các đa tạp định thức và các đa tạp liên thuộc [@harris1992]. Mumford chứng minh định lý về số chiều của thớ trong Chương I, Mục 8 [@mumford1999]. Reid định nghĩa số chiều bằng các không gian tiếp xúc và chứng minh trong Mục 6 rằng nó là bậc siêu việt của trường hàm [@reid1988].
