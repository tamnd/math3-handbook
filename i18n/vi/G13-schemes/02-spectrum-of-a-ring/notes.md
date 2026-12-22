---
title: "Ghi chú"
source: content/G13-schemes/02-spectrum-of-a-ring/notes.md
source_hash: "aa3042d2"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1882, Dedekind và Weber nghiên cứu một đường cong đại số bằng các iđêan của một vành các hàm, như trong lý thuyết số [@dedekindweber1882]. Đối với họ, một điểm là một quy tắc gán cho mỗi hàm của trường một giá trị. Năm 1928, Krull nghiên cứu các xích iđêan nguyên tố trong một vành giao hoán bất kỳ [@krull1928b]. Zariski đặt một tôpô trên tập mọi định giá của một trường hàm, và năm 1944 ông chứng minh rằng không gian này là tựa compact [@zariski1944].

Grothendieck lấy mọi iđêan nguyên tố của một vành giao hoán bất kỳ làm điểm, và bổ sung bó cấu trúc [@grothendieck1960]. Tập bài giảng của Mumford có bức hình vẽ $\operatorname{Spec}\mathbb{Z}[x]$ như một mặt phẳng nằm trên đường thẳng $\operatorname{Spec}\mathbb{Z}$ [@mumford1999]. Năm 1969, Hochster tìm ra những không gian tôpô nào là phổ của các vành [@hochster1969]. Trường hợp hữu hạn là @exr:aff-finite-space.

## Đi tiếp từ đây

Chương 3 dán các lược đồ afin thành các lược đồ. Chương 4 biến thớ của @prop:aff-fibre thành một tích thớ, và định nghĩa lược đồ con đóng một cách tổng quát. Chương 8 biến @thm:aff-exact thành một bó cho mỗi môđun, và Chương 10 nghiên cứu các vectơ tiếp xúc mà $\operatorname{Spec} k[\varepsilon]$ mang theo. G14 dùng đối đồng điều để giải thích vì sao mặt phẳng bỏ đi một điểm không phải là afin. Việc so sánh với các đa tạp bắt đầu trong G7 (@sec:vspc-link-g13).

Trong Mathlib [@mathlib2026], phổ xem như một lược đồ là `AlgebraicGeometry.Spec`, và $D(f)$ là `PrimeSpectrum.basicOpen`. Phép liên hợp của @thm:aff-adjunction là `AlgebraicGeometry.ΓSpec.locallyRingedSpaceAdjunction`, và tính đối ngẫu của @cor:aff-duality là `AlgebraicGeometry.AffineScheme.equivCommRingCat`. Đẳng cấu $u_X$ của một lược đồ afin là `AlgebraicGeometry.Scheme.isoSpec`.

## Sách khác

Hartshorne trình bày nội dung này trong Chương II, Mục 2 [@hartshorne1977]. Eisenbud và Harris giải thích các phần tử lũy linh, các giao và các lược đồ trên $\mathbb{Z}$ với nhiều hình vẽ trong các Chương I và II của họ [@eisenbudharris2000]. Chương II của Mumford ngắn và gần với hình học. Vakil trình bày các điểm và bó trong các Chương 3 và 4 của ông, với nhiều bài tập [@vakil2025].
