---
title: "Ghi chú"
source: content/P5-information-theory/05-source-coding/notes.md
source_hash: "cae6a4ef"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1948, Claude Shannon chứng minh rằng số bit cho mỗi chữ cái trong một khối đã mã hóa có thể đến gần entropy, và không cách mã hóa nào làm tốt hơn khi qua giới hạn [@shannon1948]. Bất đẳng thức cho các mã tiền tố nằm trong luận văn thạc sĩ năm 1949 của Leon Kraft [@kraft1949]. Brockway McMillan chứng minh bất đẳng thức này cho mọi mã giải mã được duy nhất vào năm 1956 [@mcmillan1956]. August Sardinas và George Patterson đưa ra phép thử với các phần dư vào năm 1953 [@sardinaspatterson1953]. David Huffman công bố thuật toán của mình vào năm 1952 [@huffman1952]. Robert Gallager tìm ra cận @eq:srcd-gallager vào năm 1978 [@gallager1978].

Mã trong @sec:srcd-elias mang tên Shannon, Robert Fano và Peter Elias, mặc dù Elias không phát minh ra nó [@verdu1998]. Jorma Rissanen mô tả một mã với các số hữu tỉ vào năm 1976 [@rissanen1976]. Cùng với Glen Langdon, ông đưa ra một dạng tổng quát vào năm 1979 [@rissanenlangdon1979]. Ian Witten, Radford Neal và John Cleary công bố vào năm 1987 một bộ mã hóa số học mà nhiều chương trình đã dùng [@wittenneal1987]. Alistair Moffat, Radford Neal và Ian Witten cải tiến bộ mã hóa này vào năm 1998 [@moffat1998].

## Đi tiếp từ đây

Chương 6 dùng các mã số học với những mô hình học từ văn bản, và bàn về các mã không cần mô hình. Chương 11 cho phép lỗi trong văn bản được đọc lại và hỏi về số bit nhỏ nhất. D12 xét thuật toán Huffman như một thuật toán tham lam và cho thời gian chạy của nó.

## Sách khác

Thomas Cover và Joy Thomas trình bày các mã cho một chữ cái và mã Huffman trong Chương 5, và các mã số học trong Chương 13 [@coverthomas2006]. Yury Polyanskiy và Yihong Wu nghiên cứu các mã có độ dài thay đổi trong Chương 10 và các mã phổ dụng trong Chương 13 của cuốn sách của họ [@polyanskiywu2025].

## Lean

Mathlib định nghĩa `InformationTheory.IsPrefixFree` và `InformationTheory.IsUniquelyDecodable` cho các tập từ. Thư viện này chứng minh rằng một mã tiền tố không chứa từ rỗng thì giải mã được duy nhất (`InformationTheory.IsPrefixFree.isUniquelyDecodable`). Mathlib cũng có các bất đẳng thức của Kraft và McMillan, dưới các tên `InformationTheory.IsPrefixFree.finsetSum_one_div_card_pow_length_le_one` và `InformationTheory.IsUniquelyDecodable.finsetSum_one_div_card_pow_length_le_one` [@mathlib2026]. Chúng tôi không tìm thấy ở đó mệnh đề đảo của bất đẳng thức Kraft, định lý Huffman và các mã số học.
