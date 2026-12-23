---
title: "Ghi chú"
source: content/T5-local-fields/03-hensels-lemma/notes.md
source_hash: "1c70d0c0"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hensel đưa ra các số $p$-adic năm 1897 [@hensel1897] và phát triển đại số của chúng trong cuốn sách năm 1908 [@hensel1908]. Bổ đề mang tên ông xuất hiện ở đó dưới dạng phân tích nhân tử: một đa thức phân tích được modulo một lũy thừa của $p$ đủ cao so với một kết thức thì phân tích được trên $\mathbb{Q}_p$. Ý tưởng này có từ trước đó. Gauss đã nâng các phép phân tích modulo $p$ lên các lũy thừa của $p$ trong một phần của *Disquisitiones* mà ông không cho in [@frei2007].

Rychlík nghiên cứu các trường đầy đủ với giá trị tuyệt đối nói chung, chứ không chỉ các trường $\mathbb{Q}_p$ [@rychlik1924]. Năm 1932, Krull nghiên cứu các định giá tổng quát [@krull1932]. Trong khung cảnh này, tính đầy đủ không phải là điều kiện thích hợp, và chính bổ đề trở thành một tính chất của vành. Azumaya đặt tên các vành có tính chất này theo tên Hensel [@azumaya1951]. Nagata dựng vành Hensel nhỏ nhất trên một vành địa phương cho trước và biến nó thành một công cụ của đại số [@nagata1962]. Trước đó, năm 1933, Schmidt đã chứng tỏ rằng một trường đầy đủ đối với hai giá trị tuyệt đối không tầm thường và không tương đương thì đóng tách được [@schmidt1933].

Năm 1969, Zassenhaus đề xuất phân tích các đa thức trên $\mathbb{Z}$ bằng cách nâng với độ chính xác nhân đôi [@zassenhaus1969]. Trong các trường hợp xấu, thời gian tìm kiếm qua các tích tăng theo hàm mũ. Phương pháp dùng dàn của Lenstra, Lenstra và Lovász đã gỡ bỏ trở ngại này năm 1982 [@lenstralenstralovasz1982]. Ngày nay, cũng thuật toán tìm vectơ ngắn này được dùng trong nhiều phần khác của lý thuyết số.

## Đi tiếp từ đây

Chương 4 dùng các căn của đơn vị làm chữ số và mô tả nhóm các phần tử khả nghịch. Trong Chương 5, @cor:lhen-ends cho phép thác triển một giá trị tuyệt đối lên một mở rộng hữu hạn, và đa giác Newton làm cho kết quả này chính xác hơn. Chương 6 phân loại các mở rộng không phân nhánh bằng @prop:lhen-roots-of-unity và phép nâng các nghiệm đơn. Chương 12 dùng hữu hạn đồng dư thức để xác định một dạng toàn phương có nghiệm trong $\mathbb{Q}_p$ hay không. Phương trình của @exr:lhen-selmer-small cho thấy rằng việc có nghiệm trong mọi $\mathbb{Q}_p$ và trong $\mathbb{R}$ không phải lúc nào cũng cho một nghiệm hữu tỉ.

Các vành Hensel là các vành địa phương của hình học trong tôpô étale. Đại số giao hoán có các định lý xấp xỉ cho chúng: với các giả thiết thích hợp, một hệ phương trình có nghiệm trong đầy đủ hóa thì có nghiệm trong vành Hensel.

## Sách khác

[@neukirch1999, Chương II, Các mục 4 và 6] chứng minh bổ đề cho các trường đầy đủ và các trường Hensel. Cách chúng tôi dùng các hệ số ở hai đầu theo cuốn sách này. [@cassels1986, Các chương 4 và 6] có nhiều ứng dụng vào các phương trình. [@serre1973, Chương II] trình bày trường hợp nhiều ẩn trên $\mathbb{Z}_p$ để chuẩn bị cho các dạng toàn phương.

Mathlib có dạng Newton cho $\mathbb{Z}_p$ với tên `hensels_lemma`, và lớp `HenselianLocalRing`. Lớp `HenselianRing`, dành cho một vành với một iđêan, có một thể hiện (instance) cho các vành đầy đủ [@mathlib2026]. Định lý `HenselianLocalRing.TFAE` so sánh các định nghĩa dùng nghiệm. Dạng với các nhân tử không có trong phiên bản mà chúng tôi dùng, nên @thm:lhen-factorization và phần 2 của @thm:lhen-henselian là những việc còn để ngỏ cho phần Lean của cuốn sách này.
