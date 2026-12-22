---
title: "Ghi chú"
source: content/A10-homological-algebra/05-ext-tor/notes.md
source_hash: "d2005843"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hilbert chứng minh định lý syzygy năm 1890, trong bài báo về các iđêan của các dạng và các bất biến của chúng [@hilbert1890]. Chuỗi của @eq:exto-hilbert-series mang tên Hilbert. Künneth tìm ra các số Betti của một tích các đa tạp năm 1923 [@kunneth1923] và phần xoắn năm 1924 [@kunneth1924]. Baer nghiên cứu các lớp mở rộng của các nhóm abel và tổng của chúng năm 1934 [@baer1934].

Eilenberg và Mac Lane đưa tôpô và các mở rộng lại với nhau năm 1942. Họ đặt tên cho nhóm $\operatorname{Ext}$ và chứng minh định lý hệ số phổ dụng cho đối đồng điều [@eilenbergmaclane1942]. Cuốn sách của Cartan và Eilenberg biến cả hai hàm tử thành các hàm tử dẫn xuất trên một vành bất kỳ, và nó có chiều toàn cục của một vành đa thức [@cartaneilenberg1956]. Yoneda mô tả $\operatorname{Ext}^n$ không dùng giải thức [@yoneda1954]. Phức của @sec:exto-koszul có tên từ công trình của Koszul về các đại số Lie [@koszul1950], và @thm:exto-cyclic-test là của Auslander [@auslander1955]. Xem thêm [@weibel1999].

## Đi tiếp từ đây

Chương 6 lấy $R = \mathbb{Z}[G]$, và Chương 7 lấy các đại số bao. Ở đó $\operatorname{Ext}^1$ và $\operatorname{Ext}^2$ phân loại các mở rộng của các nhóm và của các đại số. Chương 8 cho một dãy phổ với mỗi phép đổi vành. Trong Chương 12 một phần tử của $\operatorname{Ext}^n(A, B)$ trở thành một cấu xạ $A \to B[n]$, và tích Yoneda trở thành một hợp thành. Phức Koszul trở lại trong đại số giao hoán, ở đó đồng điều của nó đo độ sâu của một môđun.

Trong Mathlib [@mathlib2026] `CategoryTheory.Abelian.Ext` được định nghĩa trong mọi phạm trù abel bằng các cấu xạ trong phạm trù dẫn xuất, và `CategoryTheory.ShortComplex.ShortExact.extClass` là lớp của một mở rộng.

## Sách khác {#sec:exto-other-books}

Weibel [@weibel1994, Chapters 3 and 4] có mọi định lý này. Mac Lane [@maclane1963, Chapter III] bắt đầu với các mở rộng và xử lý cẩn thận các dấu của các mở rộng dài. Eisenbud [@eisenbud1995] áp dụng các giải thức tự do vào hình học.

Trước hết hãy so sánh dấu của lớp. Nhiều cuốn sách dùng các đối xích không có dấu. Đối chu trình của một mở rộng trong các sách đó là $h$ của @lem:exto-class và không phải $-h$, và với các mở rộng có độ dài $n$ sự khác nhau là dấu $\varepsilon_n$ của @eq:exto-epsilon.
