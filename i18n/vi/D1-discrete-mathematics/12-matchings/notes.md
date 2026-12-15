---
title: Ghi chú
source: content/D1-discrete-mathematics/12-matchings/notes.md
source_hash: "2e8bceb8"
translator: agent
reviewed_by: ""
---

## Lịch sử

Frobenius vào các năm 1912 và 1917, và Kőnig vào các năm 1915 và 1916, đã nghiên cứu khi nào có một tích nào đó trong khai triển của một định thức khác 0. Với một bảng gồm số 0 và số 1, câu hỏi này là một đồ thị hai phía có cặp ghép hoàn hảo hay không [@schrijver2005]. Năm 1916 Kőnig chứng minh rằng một đồ thị hai phía chính quy có một cặp ghép hoàn hảo, và các cạnh của nó chia được thành các cặp ghép hoàn hảo [@konig1916]. Năm 1931 ông chứng minh định lý về cặp ghép và phủ đỉnh [@konig1931], và Egerváry đưa ra một dạng có trọng số trong cùng năm đó [@egervary1931]. Hall chứng minh định lý của mình về hệ đại diện phân biệt năm 1935 [@hall1935]. Chứng minh ngắn bằng quy nạp của @sec:hall-theorem là chứng minh mà Halmos và Vaughan công bố năm 1950, trong một bài báo kể định lý như một bài toán hôn nhân [@halmos1950].

Năm 1891 Petersen chứng minh rằng một đồ thị 3-chính quy không có cầu có một cặp ghép hoàn hảo [@petersen1891], trong một bài báo dài về các nhân tử của đồ thị. Tutte tìm ra điều kiện cho mọi đồ thị năm 1947 [@tutte1947], và Berge mô tả các cặp ghép lớn nhất bằng đường tăng năm 1957 [@berge1957]. Edmonds đưa ra thuật toán đa thức đầu tiên cho cặp ghép lớn nhất trong đồ thị tổng quát năm 1965 [@edmonds1965]. Bài báo của ông cũng lập luận rằng một thuật toán là tốt khi thời gian chạy của nó tăng như một đa thức theo cỡ của dữ liệu vào. Hopcroft và Karp làm cho phép tìm kiếm trên đồ thị hai phía nhanh hơn năm 1973 [@hopcroft1973].

Năm 1962 Gale và Shapley mô tả các cặp ghép ổn định cho hôn nhân và cho tuyển sinh đại học [@gale1962]. Năm 1946 Birkhoff chứng minh định lý của ông về các ma trận ngẫu nhiên kép [@birkhoff1946], với một bước chính là định lý Hall.

## Đi tiếp từ đây

Định lý Kőnig là một trường hợp riêng của định lý về luồng cực đại và lát cắt cực tiểu trong mạng, và cả hai đều là các trường hợp của đối ngẫu trong quy hoạch tuyến tính. Một tập sau về thuật toán trình bày luồng, cặp ghép có trọng số và phương pháp Hungary, phương pháp tìm một cặp ghép hoàn hảo có tổng trọng số nhỏ nhất. Chương 13 tô màu các cạnh của một đồ thị, và mỗi lớp màu là một cặp ghép. Cặp ghép trong đồ thị ngẫu nhiên, và số cặp ghép hoàn hảo, chính là permanent của một ma trận, là các chủ đề của tổ hợp xác suất và tổ hợp đại số.

## Sách khác

[@west2001, Chapter 3] chứng minh các định lý của Hall, Kőnig, Tutte và Petersen, trình bày các thuật toán của chương này, và có nhiều bài tập. [@bondy2008, Chapter 16] trình bày cặp ghép một cách cẩn thận, kể cả thuật toán của Edmonds. [@diestel2017, Chapter 2] ngắn và đưa ra chứng minh của định lý Tutte mà chương này bỏ qua. [@lovasz2003, Chapter 10] là một phần nhập môn nhẹ nhàng. Gusfield và Irving đã viết một cuốn sách về cặp ghép ổn định [@gusfield1989].
