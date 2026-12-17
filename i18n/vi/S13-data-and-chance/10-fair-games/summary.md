---
title: Tóm tắt
source: content/S13-data-and-chance/10-fair-games/summary.md
source_hash: "0394874b"
translator: agent
reviewed_by: ""
---

- Ở đầu chương, Mai nghĩ rằng trò chơi tích là công bằng vì tích chỉ có thể chẵn hoặc lẻ. Nhưng 27 trong 36 cặp của hai con xúc xắc cho tích chẵn, nên Mai thắng với xác suất $\tfrac{3}{4}$.
- Một trò chơi công bằng là một trò chơi trong đó mọi người chơi có cùng xác suất thắng. Với hai người chơi và không có kết quả hòa, điều này có nghĩa là mỗi người chơi thắng với xác suất $\tfrac{1}{2}$ (@prop:fair-half).
- Để quyết định một trò chơi có công bằng hay không, hãy liệt kê các kết quả đồng khả năng trong một bảng hoặc một sơ đồ cây. Các loại kết quả không phải lúc nào cũng đồng khả năng.
- Giá trị kỳ vọng của tiền thắng là $E = p_1 \times w_1 + \ldots + p_k \times w_k$: mỗi khoản thắng nhân với xác suất của nó, rồi cộng lại.
- Tiền thắng trung bình mỗi ván của $n$ ván là cùng tổng đó với các tần số tương đối $\tfrac{f_i}{n}$ thay cho các xác suất (@prop:fair-mean). Sau nhiều ván, nó ổn định dần gần $E$.
- Giá trị kỳ vọng không phải là tiền thắng của một ván. Một trò chơi con xúc xắc có $E = 3.5$, nhưng không ván nào trả 3.5.
- Giá công bằng của một trò chơi là giá trị kỳ vọng của nó. Ở giá công bằng, tiền lời kỳ vọng và tiền lỗ kỳ vọng của người chơi cân bằng nhau (@prop:fair-balance).
- Một trò chơi không công bằng của hai người chơi trở nên công bằng với số điểm theo tỉ số $q : p$ (@prop:fair-points).
- Đồng xu không có trí nhớ: sau bất kỳ danh sách kết quả nào, lần tung tiếp theo ra mặt ngửa với xác suất $\tfrac{1}{2}$ (@prop:fair-memory).
- Một chuỗi kết quả liên tiếp là một khối các kết quả giống nhau. Các lần tung thật có khoảng một lần đổi cho mỗi hai cặp cạnh nhau, và các chuỗi dài thường gặp.

## Ký hiệu

- $E$: giá trị kỳ vọng của tiền thắng của một trò chơi.
- $w_1, \ldots, w_k$ và $p_1, \ldots, p_k$: các khoản thắng có thể có của một trò chơi và xác suất của chúng.
- $f_i$: số ván, trong $n$ ván, có khoản thắng $w_i$.
- $c$: giá của một ván.
- $G$ và $L$: tiền lời kỳ vọng và tiền lỗ kỳ vọng của người chơi ở giá $c$.
