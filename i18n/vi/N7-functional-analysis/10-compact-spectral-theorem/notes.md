---
title: "Ghi chú"
source: content/N7-functional-analysis/10-compact-spectral-theorem/notes.md
source_hash: "b0036348"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hilbert khởi đầu lý thuyết này năm 1904, trong bài đầu tiên của loạt thông báo của ông về phương trình tích phân [@hilbert1904]. Ông xem một phương trình với nhân đối xứng liên tục như một giới hạn của các hệ tuyến tính, và khai triển các hàm theo các hàm riêng. Năm 1907, Schmidt chứng minh các kết quả này mà không cần giới hạn của ma trận [@schmidt1907]. Trong cùng bài báo đó, ông khai triển một nhân không đối xứng theo các cặp hàm, ở dạng @eq:cst-schmidt, và tìm xấp xỉ tốt nhất của nó bằng các tổng của $N$ tích, như trong @exr:cst-schmidt-best.

Năm 1909, Mercer chứng minh rằng một nhân liên tục kiểu dương là tổng đều của chuỗi hàm riêng của nó [@mercer1909]. Năm 1912, Weyl tìm ra định luật @eq:cst-weyl cho số trị riêng của một màng rung [@weyl1912]. Fischer đã tìm ra dạng min-max của các trị riêng của một dạng toàn phương năm 1905 [@fischer1905]. Năm 1920, Courant biến nó thành một phương pháp cho các toán tử vi phân [@courant1920]. Cuốn sách của Riesz và Szőkefalvi-Nagy chứng minh các định lý của chương này cho các toán tử compact trừu tượng, theo thứ tự của Mục 10.2 [@riesznagy1955].

## Đi tiếp từ đây

Chương 11 định nghĩa các hàm của một phần tử chuẩn tắc của một C*-đại số, và như vậy mở rộng @eq:cst-function từ các trị riêng của một toán tử compact sang toàn bộ phổ. N12 chứng minh định lý phổ cho các toán tử tự liên hợp không compact, và cho các toán tử không bị chặn như $-d^2/dx^2$, với một tích phân trên phổ thay cho tổng.

## Sách khác

[@lax2002, Chapters 28 to 30] chứng minh định lý phổ cho các toán tử đối xứng compact, đưa ra các ví dụ từ các toán tử tích phân và toán tử vi phân, và trình bày các giá trị kỳ dị, lớp vết và lớp Hilbert-Schmidt. [@brezis2011, Chapter 6] chứng minh định lý bằng lý thuyết phổ của các toán tử compact, và Chương 8 áp dụng nó cho các bài toán Sturm-Liouville.

Mathlib có định lý này cho một toán tử đối xứng compact trên một không gian Hilbert phức hoặc thực [@mathlib2026]. `ContinuousLinearMap.orthogonalComplement_iSup_eigenspaces_eq_bot` nói rằng các không gian riêng sinh ra một không gian con trù mật, tức là phần 3 của @thm:cst-spectral. Nguyên lý min-max, các toán tử Hilbert-Schmidt, lớp vết và định lý Mercer chưa có trong Mathlib.
