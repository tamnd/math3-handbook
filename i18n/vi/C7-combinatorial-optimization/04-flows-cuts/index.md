---
title: "Luồng và lát cắt"
source: content/C7-combinatorial-optimization/04-flows-cuts/index.md
source_hash: "9d75b278"
translator: agent
reviewed_by: ""
---

Trên bản đồ của tám thị trấn, con số ở mỗi con đường bây giờ là một khả năng thông qua, tính bằng số xe tải mỗi phút. Mỗi phút có bao nhiêu xe tải có thể rời A và đến F? Các con đường ở A đủ chỗ cho chín xe, các con đường ở F đủ chỗ cho năm xe. Nhưng chỉ ba xe đến nơi. @fig:fcut-opening cho thấy lý do: mỗi đường đi từ A đến F đều dùng một trong các con đường CD, CF và DE, mà mỗi con đường này chỉ chở được một xe.

::: figure fig:fcut-opening {fig=c7-fcut-opening width=0.8}
Bản đồ với các khả năng thông qua. Con số trên một con đường là số xe tải mỗi phút mà nó chở được theo mỗi chiều. Đường cong nét đứt bao quanh các thị trấn D, F và G. Nó chỉ cắt ba con đường nét đậm CD, CF và DE, và cả ba cộng lại chở được 3 xe tải. Vậy mỗi phút không thể có quá 3 xe tải đi vào ba thị trấn này.
:::

Luồng và lát cắt là hai mặt của một bài toán quy hoạch tuyến tính. D12 đã chỉ ra cách tìm chúng. Chương này đòi hỏi nhiều hơn: các thuật toán nhanh hơn, các luồng có chi phí nhỏ nhất, và các lát cắt nhỏ nhất giữa mọi cặp thị trấn cùng một lúc. Hầu như câu trả lời nào cũng đi kèm một chứng chỉ mà một chương trình riêng có thể kiểm tra.

Mục 4.2 và 4.3 xét luồng lớn nhất, Mục 4.4 đến 4.6 xét luồng có chi phí, còn Mục 4.7 và 4.8 xét các lát cắt nhỏ nhất của cả một mạng. Mục 4.9 đếm số bước của các chương trình.

## Mục tiêu

Sau chương này, bạn có thể:

- viết bài toán luồng và bài toán đối ngẫu của nó, và biến một lát cắt phân số thành một lát cắt không đắt hơn;
- tách một luồng thành nhiều nhất $m$ đường đi và chu trình;
- chạy thuật toán đẩy và gán nhãn lại bằng tay, và chứng minh cận $O(n^2 m)$;
- chứng minh bằng các giá rằng một luồng có chi phí nhỏ nhất, hoặc cải thiện nó dọc theo một chu trình âm;
- tìm luồng rẻ nhất bằng các đường đi ngắn nhất liên tiếp và bằng các chu trình có trung bình nhỏ nhất, và nói được cận nào đúng cho mỗi cách;
- dựng, bằng $n - 1$ lần tính luồng, một cây cho thấy một lát cắt nhỏ nhất giữa hai đỉnh bất kỳ;
- tìm lát cắt nhỏ nhất của một đồ thị mà không cần luồng, và cho một cận của số lát cắt nhỏ nhất.

## Kiến thức cần có

Từ D12, bạn cần [[flow-network|mạng luồng]], [[residual-network|mạng thặng dư]] (@def:flw-residual), định lý về luồng lớn nhất và lát cắt nhỏ nhất (@thm:flw-max-flow-min-cut) và các luồng nguyên (@thm:flw-integrality). Từ Chương 2, bạn cần tính đối ngẫu cho mọi dạng (@prop:pldy-duality). Từ Chương 3, bạn cần các thế chấp nhận được và chi phí rút gọn (@def:spst-potential), cùng trung bình nhỏ nhất của một chu trình (@def:spst-mean-cycle). Từ D1, bạn cần thuật toán Dijkstra (@alg:dijkstra).
