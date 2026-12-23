---
title: "Ghi chú"
source: content/G12-lie-groups/05-haar-measure/notes.md
source_hash: "0a1e719a"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1897, Hurwitz dựng các bất biến của một nhóm liên tục bằng cách lấy tích phân trên nhóm, với các nhóm quay là ví dụ chính [@hurwitz1897]. Weyl dùng các tích phân như vậy cho các biểu diễn của các nhóm nửa đơn [@weyl1925]. Haar dựng một độ đo bất biến trên mỗi nhóm compact địa phương có một cơ sở đếm được [@haar1933]. Weil chứng minh sự tồn tại và tính duy nhất cho mọi nhóm compact địa phương [@weil1940].

Crofton nghiên cứu các đường thẳng được vẽ ngẫu nhiên trong một mặt phẳng [@crofton1868]. Stewart viết các ma trận trực giao ngẫu nhiên thành tích của các phép phản xạ Householder [@stewart1980]. Diaconis và Shahshahani đưa ra một thuật toán dùng một chuỗi các nhóm con của một nhóm compact [@diaconisshahshahani1987]. Với $n$ lớn, Weingarten so sánh trung bình của các tích của các phần tử với trung bình của các tích của các số có phân phối chuẩn độc lập [@weingarten1978]. Collins và Śniady có các công thức chính xác cho các đa thức theo các phần tử của một ma trận unita ngẫu nhiên, với mọi $n$ [@collinssniady2006].

## Sách khác

[@knapp2023, Chapter VIII] và [@lee2013, Chapter 16] xét tích phân trên các nhóm Lie và trên các đa tạp. Với các nhóm compact, xem [@broeckertomdieck1985, Chapter I] và [@duistermaatkolk2000, Chapter 3].

Một số tác giả gọi nghịch đảo của $\Delta_G$ của ta là hàm modula. Mathlib làm như vậy trong `MeasureTheory.Measure.modularCharacter` [@mathlib2026]. Nó cũng có `MeasureTheory.Measure.haarMeasure` và `haarMeasure_unique`, và các độ đo trên các thương trong `Haar/Quotient.lean`.

Chương 6 dùng các trung bình cho $SU(2)$, và Chương 7 dùng chúng cho mọi nhóm compact.
