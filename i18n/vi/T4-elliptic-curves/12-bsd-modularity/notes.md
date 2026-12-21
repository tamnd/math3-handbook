---
title: "Ghi chú"
source: content/T4-elliptic-curves/12-bsd-modularity/notes.md
source_hash: "45e12ac2"
translator: agent
reviewed_by: ""
---

## Lịch sử

Birch và Swinnerton-Dyer chạy phép xuống thang 2 trên máy tính EDSAC 2 ở Cambridge [@birch1963]. Trong bài báo thứ hai, họ đặt các hạng của các đường cong $y^2 = x^3 - Dx$ cạnh các tích của @eq:bsdm-partial-product, và phát biểu giả thuyết [@birch1965]. Tate viết lại nó dưới dạng @eq:bsdm-strong, với nhóm Ш thay cho các nhân tử hiệu chỉnh của họ.

Taniyama nêu câu hỏi về tính modula vào năm 1955, và Shimura làm cho nó chính xác. Weil nối nó với các phương trình hàm của các dạng xoắn của $L(E, s)$ [@weil1967]. Coates và Wiles chứng minh trường hợp đầu tiên của giả thuyết, cho các đường cong có phép nhân phức và $L(E, 1) \ne 0$ [@coates1977].

Frey đề xuất đường cong của ông vào năm 1986 [@frey1986]. Serre làm chính xác mối liên hệ với các dạng modula có mức thấp hơn trong các giả thuyết của ông về các biểu diễn Galois modulo $p$ [@serre1987], và Ribet chứng minh trường hợp mà bài toán Fermat cần [@ribet1990]. Gross và Zagier chứng minh công thức của họ cho độ cao của các điểm Heegner [@gross1986], và Kolyvagin chặn các nhóm Selmer bằng các điểm này [@kolyvagin1988]. Wiles chứng minh tính modula cho các đường cong nửa ổn định, và cùng với nó là định lý lớn Fermat [@wiles1995], với một bước làm chung với Taylor [@taylorwiles1995]. Breuil, Conrad, Diamond và Taylor bỏ được điều kiện nửa ổn định vào năm 2001 [@breuil2001]. Bhargava và Shankar chặn hạng trung bình vào năm 2015 [@bhargava2015].

## Sách khác

[@silverman2009, Appendix C] phát biểu giả thuyết và định lý modula, kèm tài liệu tham khảo, và [@silverman2009, Chapter VII] trình bày các kiểu rút gọn và các số Tamagawa. [@diamond2005] xây dựng các dạng modula cho $\Gamma_0(N)$, các toán tử Hecke và cách dựng Eichler-Shimura, và kết thúc bằng định lý modula dưới nhiều dạng của nó. [@cremona1997] đưa ra các thuật toán cho độ dẫn, các ký hiệu modula và các hệ số đầu, cùng các bảng đường cong có độ dẫn nhỏ. [@washington2008] và [@husemoller2004] mỗi cuốn đều phác thảo chứng minh định lý lớn Fermat.

## Liên kết

N5, Chương 12 đưa ra tích Euler của $\zeta$ và thác triển của nó bằng hàm theta, mô hình cho Mục 12.2. N5, Chương 13 đưa ra nhóm modula và miền cơ bản của nó, điểm xuất phát của Mục 12.4. T1, Chương 9 phát biểu định lý lớn Fermat và chứng minh trường hợp $n = 4$ của nó.

Trong Mathlib [@mathlib2026], `WeierstrassCurve.LSeries` và `WeierstrassCurve.LFunction` là chuỗi L và hàm L của @def:bsdm-l-function. Các nhân tử địa phương của @prop:bsdm-local-factor là `WeierstrassCurve.localEulerFactor`. Các kiểu rút gọn là `WeierstrassCurve.HasGoodReduction`, `WeierstrassCurve.HasMultiplicativeReduction` và `WeierstrassCurve.HasAdditiveReduction`. Các dạng modula và các dạng cusp là `ModularForm` và `CuspForm`. Trường hợp $n = 4$ của @thm:bsdm-flt là `fermatLastTheoremFour`, cho phát biểu `FermatLastTheoremFor`. Độ dẫn, định lý modula và giả thuyết hiện chưa có trong Mathlib.

## Đi tiếp từ đây

T16, T7, T12 và T10 tiếp tục chủ đề này, như Mục 12.6 mô tả. T12 cũng theo dõi chứng minh của định lý modula.
