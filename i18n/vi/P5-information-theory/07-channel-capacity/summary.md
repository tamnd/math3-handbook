---
title: "Tóm tắt"
source: content/P5-information-theory/07-channel-capacity/summary.md
source_hash: "b9d323d7"
translator: agent
reviewed_by: ""
---

- Dung lượng của một kênh là thông tin lớn nhất trên mọi phân phối đầu vào. Giá trị lớn nhất tồn tại, và không vượt quá $\log \min(|\mathcal{X}|, |\mathcal{Y}|)$ (@thm:cpty-exists).
- Mỗi phân phối $r$ trên các đầu ra cho cận trên $\max_x D(W_x \,\Vert\, r)$, theo đẳng thức trong @lem:cpty-compensation.
- Một phân phối đầu vào là tốt nhất khi và chỉ khi mọi chữ cái được dùng có cùng độ phân kỳ so với phân phối đầu ra và không chữ cái nào có độ phân kỳ lớn hơn (@thm:cpty-kkt). Độ phân kỳ chung đó bằng $C$.
- Vậy $C$ là bán kính của các hàng quanh một tâm $q^*$, là phân phối đầu ra của mỗi phân phối đầu vào tốt nhất (@cor:cpty-minimax).
- Với một kênh đối xứng, phân phối đều là tốt nhất (@thm:cpty-symmetric). Các dung lượng là $1 - h(\varepsilon)$ cho kênh nhị phân đối xứng, $1 - \alpha$ cho kênh xóa và $\log 13$ cho máy chữ (@prop:cpty-examples).
- Thuật toán Blahut-Arimoto nhân mỗi trọng số với lũy thừa của 2 có số mũ là độ phân kỳ của chữ cái tương ứng. Sai số của thuật toán sau $t$ bước không vượt quá $\frac1t \log |\mathcal{X}|$, và mỗi bước cho các cận từ cả hai phía (@thm:cpty-blahut-arimoto).
- Với $n$ lần dùng không nhớ và không có phản hồi, thông tin không vượt quá tổng theo các lần dùng (@thm:cpty-n-letters). Khi dùng song song, các dung lượng cộng lại (@cor:cpty-product). Với một lựa chọn, các số $2^C$ cộng lại (@prop:cpty-sum).
- Dung lượng không sai số là giới hạn của $\frac1n \log \alpha_n$ (@prop:cpty-zero-limit). Dung lượng này nằm giữa 0 và $C$, và chỉ phụ thuộc vào việc những chữ cái nào có thể nhầm lẫn với nhau.
- Cái giá nhỏ nhất của việc không biết nguồn nào trong số hữu hạn nguồn đã viết ra một văn bản là dung lượng của kênh từ các nguồn đến các văn bản (@thm:cpty-redundancy).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $W^n$ | kênh cho các từ, $n$ lần dùng $W$ không nhớ | @sec:cpty-channels |
| $C(W)$, $C$ | dung lượng, tính bằng bit trên mỗi lần dùng kênh | @sec:cpty-capacity |
| $q^*$ | phân phối đầu ra chung của mọi phân phối đầu vào tốt nhất | @sec:cpty-kkt |
| $p_t$ | phân phối đầu vào ở bước $t$ của thuật toán | @sec:cpty-blahut |
| $\alpha_n$ | số lớn nhất các từ độ dài $n$ trong đó không có hai từ nào có thể nhầm lẫn với nhau | @sec:cpty-composition |
| $C_0(W)$ | dung lượng không sai số | @sec:cpty-composition |
| $R(\Theta)$ | cái giá của việc không biết nguồn nào trong $\Theta$ đang hoạt động | @sec:cpty-redundancy |
