---
title: Ghi chú
source: content/F5-computability/06-halting-problem/notes.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

## Lịch sử

Turing dựng máy phổ dụng năm 1936. Trong cùng bài báo đó, ông chứng minh rằng không có máy nào quyết định được một máy có in ra vô hạn chữ số hay không, và từ đó suy ra rằng Entscheidungsproblem không có lời giải [@turing1937]. Church đã đi tới cùng câu trả lời vài tháng trước đó [@church1936]. Kleene đưa ra các chỉ số của hàm đệ quy bộ phận và định lý s-m-n năm 1938, trong một bài báo về các hệ ký hiệu cho số thứ tự [@kleene1938]. Radó định nghĩa các hàm hải ly bận rộn năm 1962 và chứng minh rằng chúng tăng nhanh hơn mọi hàm tính được [@rado1962]. Bài toán Collatz có từ những năm 1930, và Lagarias đã tổng quan những gì đã biết về nó [@lagarias1985].

## Đi tiếp từ đây

Chương 7 quy dẫn $K$ về các bài toán khác bằng định lý s-m-n và chứng minh định lý Rice, rằng mọi tính chất không tầm thường của các hàm được tính bởi chương trình đều không quyết định được. Chương 8 nghiên cứu các tập mà phép chạy đan xen liệt kê ra, các tập liệt kê được bằng máy tính, và chứng minh định lý đệ quy bằng bổ đề độn. Chương 9 rút ra định lý bất toàn của Gödel từ tính không quyết định được của $K$, và Chương 10 đặt $K$ và tập các chương trình toàn phần vào phân cấp số học. Chương 14 chuyển từ câu hỏi một chương trình có dừng hay không sang câu hỏi nó mất bao nhiêu bước, câu hỏi mà @prop:halt-time-bound để ngỏ.

## Sách khác

[@cutland1980] chứng minh chương trình phổ dụng, định lý s-m-n và tính không quyết định được của bài toán dừng cho máy thanh ghi không giới hạn, gần với dạng ở đây. [@kleene1952] trình bày chúng cho các hàm đệ quy tổng quát và máy Turing, và [@mathlib2026] cho các mã của Mathlib.
