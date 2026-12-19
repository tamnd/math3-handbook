---
title: Ghi chú
source: content/T4-elliptic-curves/02-group-law/notes.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

## Lịch sử

Diophantus và Fermat tạo ra các điểm hữu tỉ mới trên các đường bậc ba từ các điểm cũ bằng các đường thẳng qua những điểm đã biết. Euler dùng cùng cách đó cho tổng của hai lập phương, và André Weil theo dõi các bước này từ Diophantus đến Legendre [@weil1984]. Không ai trong số họ nói đến một nhóm.

Henri Poincaré đặt câu hỏi đó năm 1901 [@poincare1901]. Ông cộng các điểm trên một đường bậc ba giống 1 bằng dây cung và tiếp tuyến, và hỏi số điểm nhỏ nhất mà từ đó sinh ra mọi điểm hữu tỉ. Số đó về sau trở thành hạng, và Chương 4 chứng minh câu trả lời của Mordell rằng nó hữu hạn.

Arthur Cayley phát biểu một dạng của định lý trong @sec:glaw-associativity năm 1843, và Isaak Bacharach sửa lại nó năm 1886. Trường hợp hai đường bậc ba thường được ghi công cho Michel Chasles.

Năm 1928, Trygve Nagell đưa ra một cách tường minh để đưa một đường bậc ba giống 1 có một điểm hữu tỉ về một phương trình Weierstrass [@nagell1928]. Phép rút gọn của ông là @thm:glaw-cubic-to-weierstrass, cùng với bước bổ sung của @exr:glaw-nagell khi điểm đó không phải là điểm uốn.

Phương trình Weierstrass tổng quát được xây dựng để lý thuyết đúng trong mọi đặc số, kể cả khi rút gọn theo môđulô 2 và 3. J. W. S. Cassels viết một giáo trình ngắn xuất phát từ luật nhóm của một đường bậc ba [@cassels1991], và Dale Husemöller viết đầy đủ dạng đầy đủ cùng các dạng chuẩn tắc của nó [@husemoller2004].

## Đi tiếp từ đây

Chương 3 tìm các điểm có cấp hữu hạn của $E(\mathbb{Q})$ và rút gọn các đường cong theo môđulô các số nguyên tố, ở đó $\Delta$ chỉ ra các số nguyên tố xấu. Chương 4 chứng minh định lý Mordell, và Chương 5 tính hạng bằng phép xuống thang.

Chương 6 chặn $\#E(\mathbb{F}_p)$ bằng định lý Hasse, và Chương 7 dùng các nhóm này cho mật mã và phân tích thừa số, dựa trên `examples/T4/ellcurve`. Chương 8 quay lại $E(\mathbb{C})$, và Chương 9 nghiên cứu các ánh xạ bảo toàn luật nhóm và bất biến j.

## Sách khác

[@silvermantate2015, Chapter 1] vẽ luật nhóm ở mức của chương này và giải thích tính kết hợp bằng định lý tám điểm. [@cassels1991] thêm các số $p$-adic, và [@husemoller2004] trình bày đầy đủ phương trình Weierstrass dạng đầy đủ cùng các dạng chuẩn tắc của nó.

Trong Mathlib [@mathlib2026], một phương trình Weierstrass là một `WeierstrassCurve`, với `WeierstrassCurve.Δ` và `WeierstrassCurve.j`. Instance `WeierstrassCurve.Affine.Point.instAddCommGroup` chính là @thm:glaw-group-law. @thm:glaw-j-classifies là `WeierstrassCurve.exists_variableChange_of_j_eq`. Mathlib chứng minh tính kết hợp thông qua nhóm lớp của vành tọa độ.

## Liên kết

N5, Chương 13 dựng đường cong eliptic trên $\mathbb{C}$ từ một lưới, và định lý cộng của nó (@thm:ell-addition) là luật nhóm của chương này trên $\mathbb{C}$. A3, Chương 8 cho cấu trúc của các nhóm abel hữu hạn (@thm:fab-structure), và cấu trúc đó mô tả các nhóm $E(\mathbb{F}_p)$ của @sec:glaw-fields. A5, Chương 10 định nghĩa biệt thức của một đa thức (@def:cgal-discriminant), và @def:glaw-discriminant bằng 16 lần biệt thức của đa thức bậc ba.
