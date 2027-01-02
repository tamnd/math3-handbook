---
title: "Tóm tắt"
source: content/C21-game-theory/03-nash-fixed-points/summary.md
source_hash: "0124b643"
translator: agent
reviewed_by: ""
---

- Ánh xạ Nash chuyển mỗi chiến lược hỗn hợp về phía các chiến lược thuần tốt hơn, tỉ lệ với phần lợi (@def:nfix-nash-map). Nó liên tục, và các điểm bất động của nó đúng là các cân bằng Nash (@thm:nfix-nash). Phép lặp của nó không nhất thiết hội tụ, như trò khớp đồng xu cho thấy (@sec:nfix-opening).
- Một phép gán nhãn Sperner của lưới $V_k$ trong một đơn hình có một số lẻ ô Kuhn đủ nhãn (@thm:nfix-sperner). Chứng minh đếm các cửa: một ô đủ nhãn có một cửa, mọi ô khác không có cửa nào hoặc có hai cửa, và các cửa trên biên là các ô đủ nhãn của một mặt (@lem:nfix-kuhn-cells, @lem:nfix-doors).
- Một ánh xạ liên tục từ một tập lồi compact khác rỗng của $\mathbb{R}^d$ vào chính nó có một điểm bất động (@thm:nfix-brouwer). Với đơn hình, gán nhãn bằng một tọa độ không tăng và cho các ô nhỏ dần. Với một tập tổng quát, dùng một đơn hình lớn và phép chiếu.
- Mọi trò chơi hữu hạn đều có một cân bằng Nash, và một trò chơi đối xứng có một cân bằng đối xứng (@thm:nfix-nash, @prop:nfix-symmetric).
- Với các ánh xạ đa trị vào một tập compact, có đồ thị đóng tương đương với nửa liên tục trên theo Berge (@prop:nfix-closed-graph). Nếu tập lựa chọn thay đổi một cách nửa liên tục trên và nửa liên tục dưới theo Berge, thì các lựa chọn tốt nhất lập thành một ánh xạ đa trị nửa liên tục trên theo Berge và giá trị tốt nhất liên tục (@prop:nfix-maximum).
- Một ánh xạ đa trị từ một tập lồi compact khác rỗng vào chính nó, với các giá trị lồi khác rỗng và đồ thị đóng, có một điểm bất động (@thm:nfix-kakutani). Định lý này cho các cân bằng thuần của các trò chơi lõm, như cạnh tranh Cournot với giới hạn công suất (@thm:nfix-concave-games, @ex:nfix-cournot-capacity).
- Phép đi qua các cửa với một lớp thêm vào bắt đầu tại một ô đã biết và kết thúc tại một ô đủ nhãn. Nó cho một điểm bất động xấp xỉ cấp $\delta$ sau nhiều nhất $n! (k + 1)^n$ lần tính giá trị (@alg:nfix-door-walk, @prop:nfix-door-walk). Trong một mô hình truy vấn rời rạc, trường hợp xấu nhất cần cỡ $m^{d - 1}$ truy vấn trên một lưới $d$ chiều có cạnh $m$ (@prop:nfix-hpv).
- Trò chơi Hex không thể kết thúc hòa, và sự kiện này kéo theo định lý Brouwer cho hình vuông (@prop:nfix-gale-hex).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Sigma$ | tập các bộ chiến lược hỗn hợp của một trò chơi hữu hạn | @sec:nfix-opening |
| $g_{i t}$ | phần lợi của người chơi $i$ từ chiến lược thuần $t$ | @sec:nfix-opening |
| $\varphi$ | ánh xạ Nash của một trò chơi hữu hạn | @sec:nfix-opening |
| $V_k$ | lưới có độ mịn $k$ trong một đơn hình | @sec:nfix-sperner |
| $Y_k$ | miền của các tổng riêng của các điểm của $V_k$ | @sec:nfix-sperner |
| $\lambda$ | một phép gán nhãn Sperner của $V_k$ | @sec:nfix-sperner |
| $F \colon X \rightrightarrows Y$ | một ánh xạ đa trị từ $X$ vào $Y$ | @sec:nfix-correspondences |
| $\operatorname{Gr} F$ | đồ thị của một ánh xạ đa trị | @sec:nfix-correspondences |
| $B_i$ | ánh xạ phản ứng tốt nhất của người chơi $i$ | @sec:nfix-correspondences |
