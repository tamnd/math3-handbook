---
title: Hoán vị và tổ hợp
source: content/D1-discrete-mathematics/02-permutations-combinations/index.md
source_hash: "f56461b5"
translator: agent
reviewed_by: ""
---

Tám vận động viên xuất phát trong một cuộc đua, và ba người về đầu nhận huy chương. Bục trao giải có thể có bao nhiêu kết quả? Huy chương vàng có 8 người có thể giành, sau đó huy chương bạc có 7, rồi huy chương đồng có 6, nên có $8 \cdot 7 \cdot 6 = 336$ bục trao giải. Giờ hãy hỏi câu thứ hai: có bao nhiêu nhóm ba vận động viên có thể đứng trên bục, nếu ta không quan tâm ai giành huy chương nào? Mỗi nhóm ba người xuất hiện trong $3 \cdot 2 \cdot 1 = 6$ bục trao giải, mỗi bục ứng với một thứ tự của ba người đó, nên có $336 / 6 = 56$ nhóm. Phép đếm thứ nhất đếm các cách sắp xếp, trong đó thứ tự có ý nghĩa; phép đếm thứ hai đếm các cách chọn, trong đó thứ tự không có ý nghĩa.

::: figure fig:permutations-tree {fig=d1-permutations-tree width=0.85}
Cây các cách sắp xếp ba chữ cái $a$, $b$, $c$. Chữ cái đầu có 3 lựa chọn, chữ cái thứ hai có 2 và chữ cái thứ ba có 1, nên cây có $3 \cdot 2 \cdot 1 = 6$ lá. Đọc từ trên xuống dưới, các lá xếp theo thứ tự từ điển.
:::

Chương này đếm các cách sắp xếp và các cách chọn, có lặp và không lặp. Quy tắc nhân của Chương 1 đếm các cách sắp xếp, như ở @fig:permutations-tree. Chia cho số thứ tự sẽ biến các cách sắp xếp thành các cách chọn. Hai ý tưởng nữa hoàn tất các phép đếm cơ bản: phương pháp sao và vạch cho tổ hợp lặp, và hệ số đa thức cho các từ có chữ cái lặp lại. Sau đó chương đếm các cách xếp chỗ quanh một bàn tròn, trong đó hai cách xếp sai khác một phép quay được xem là như nhau. Chương kết thúc bằng một bảng gồm mười hai phép đếm cơ bản, đưa toàn bộ chủ đề vào một trật tự.

## Mục tiêu

Học xong chương này, bạn có thể:

- đếm các chỉnh hợp chập $k$ của $n$ đối tượng bằng giai thừa giảm, và đếm các hoán vị của $n$ đối tượng bằng $n!$;
- đếm các tập con $k$ phần tử của một tập $n$ phần tử, và chứng minh công thức từ quy tắc nhân;
- đếm các tổ hợp lặp bằng phương pháp sao và vạch, và đếm các nghiệm nguyên không âm của $x_1 + \dots + x_m = k$;
- đếm các từ có số lần xuất hiện của mỗi chữ cái cho trước bằng hệ số đa thức;
- đếm các cách sắp xếp sai khác một phép quay khi không có cách sắp xếp nào được giữ nguyên bởi một phép quay, và hiểu vì sao phép chia thất bại trong trường hợp ngược lại;
- xếp một bài toán đếm vào bảng các quả bóng và các hộp, và liệt kê các hoán vị và các tập con bằng một chương trình.

## Kiến thức cần có

Bạn cần Chương 1: [[sum-rule|quy tắc cộng]], [[product-rule|quy tắc nhân]], [[word|các từ]], [[bijective-proof|chứng minh song ánh]] và [[double-counting|đếm bằng hai cách]]. Từ F1, bạn cần các hàm [[bijective]] và [[injective]], cùng giai thừa $n!$ của F1 Chương 7, với $0! = 1$. F1 Chương 7 cũng định nghĩa các hệ số nhị thức bằng quy tắc Pascal; chương này gặp lại chúng dưới dạng các số đếm, và Chương 3 so sánh hai cách nhìn đó.
