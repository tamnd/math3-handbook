---
title: Ghi chú
source: content/G2-classical-geometry/11-disc-half-plane/notes.md
source_hash: "a8a8d68b"
translator: agent
reviewed_by: ""
---

## Lịch sử

Phép nghịch đảo qua một đường tròn đã được nhiều nhà hình học dùng trong nửa đầu thế kỷ mười chín. August Möbius lấy nó làm nền cho một hình học năm 1855. Hình học về quan hệ đường tròn của ông nghiên cứu các ánh xạ biến đường tròn thành đường tròn, tức là các ánh xạ của nhóm nghịch đảo, và tỉ số kép mà chúng giữ nguyên [@mobius1855].

Eugenio Beltrami đưa ra mô hình đầu tiên của hình học Lobachevsky năm 1868 [@beltrami1868]. Ông chứng tỏ rằng hình học đó đúng trên các mặt có độ cong âm không đổi, và ông vẽ nó trong một đĩa mà các đường thẳng là các dây cung, tức là mô hình của @exr:pdh-beltrami. Felix Klein tìm ra cùng đĩa đó từ một đường cônic trong hình học xạ ảnh năm 1871 [@klein1871]. Henri Poincaré gặp đĩa và nửa mặt phẳng năm 1882, khi nghiên cứu các nhóm ánh xạ $z \mapsto (az + b)/(cz + d)$ tác động gián đoạn, mà ông gọi là các nhóm Fuchs [@poincare1882]. Ông thấy rằng các ánh xạ này là các phép đẳng cự của một mặt phẳng hyperbolic được vẽ với các góc đúng, và ông chứng minh định lý về đa giác mà ta trích dẫn trong @thm:pdh-tilings.

Harold Coxeter vẽ các phép lát của đĩa, và Maurits Escher làm bốn bản khắc gỗ Circle Limit của ông từ một hình vẽ như vậy. Năm 1979 Coxeter chứng tỏ rằng các cung trắng của Circle Limit III là các đường cách đều, không phải các đường thẳng, và tính góc của chúng với biên [@coxeter1979].

## Đi tiếp từ đây

Chương 12 dựng mô hình Klein, trong đó các đường thẳng là các dây cung, và đặt ba hình học của mặt phẳng vào chương trình của Klein. N5 nghiên cứu các ánh xạ Möbius như các song ánh chỉnh hình của mặt cầu Riemann, chứng minh bổ đề Schwarz-Pick cho khoảng cách của @prop:pdh-distance-disc, và dùng nhóm modula của Mục 11.6. G3 gặp lại nửa mặt phẳng như mặt với mêtric $(dx^2 + dy^2)/y^2$ có độ cong không đổi $-1$, và G25 nghiên cứu các nhóm phép đẳng cự tác động gián đoạn và các mặt mà chúng cho.

## Sách khác

Needham (2023) trình bày phép nghịch đảo, các ánh xạ Möbius và hai mô hình với nhiều hình vẽ, ở Chương 3 và 6 [@needham2023]. Stillwell (2005) dựng nửa mặt phẳng từ các phép phản xạ qua các đường thẳng của nó, như ta làm [@stillwell2005]. Cannon, Floyd, Kenyon và Parry (1997) đưa ra các ánh xạ giữa năm mô hình cùng với công thức của chúng [@cannon1997]. Ratcliffe (2019) chứng minh định lý Poincaré về đa giác trong số chiều bất kỳ [@ratcliffe2019].

Mathlib có phép nghịch đảo qua một mặt cầu dưới dạng `EuclideanGeometry.inversion`, với `EuclideanGeometry.inversion_inversion` và `EuclideanGeometry.inversion_of_mem_sphere`. Nó có nửa mặt phẳng trên dưới dạng `UpperHalfPlane` cùng với khoảng cách của nó, `UpperHalfPlane.cosh_dist`, tác động của $\mathrm{SL}_2(\mathbb{R})$ bằng các phép đẳng cự, và miền cơ bản của nhóm modula dưới dạng `ModularGroup.fd`. Nó chưa có mô hình đĩa và chưa có công thức diện tích [@mathlib2026].
