---
title: "Trung Quốc và Ấn Độ: Cửu chương toán thuật, Aryabhata, Brahmagupta và các chuỗi Kerala"
source: content/F12-history-of-mathematics/05-china-and-india/index.md
source_hash: "2d5c08d9"
translator: agent
reviewed_by: ""
---

Chương này đọc năm văn bản. Cửu chương toán thuật đến với chúng ta cùng lời chú giải mà Liu Hui viết năm 263. Một câu thơ của Aryabhata cho một niên đại mà người dịch ông đọc là năm 499, và Brahmagupta viết vào năm 628. Bhaskara II hoàn thành tác phẩm lớn của ông năm 1150. Các chuỗi cho $\pi/4$ của trường phái Madhava ở Kerala được thuật lại bằng tiếng Anh năm 1834. Mỗi văn bản cho một quy tắc, và mỗi quy tắc có một dạng hiện đại với một chứng minh. Chương này cũng hỏi dạng hiện đại bỏ sót điều gì. @fig:cnin-board cho thấy quy tắc đầu tiên, quy tắc mà Cửu chương toán thuật thực hiện trên một bảng que tính.

::: figure fig:cnin-board {fig=f12-cnin-board width=0.8}
Bài toán 1 của chương fangcheng trên một bảng que tính, với một cột cho mỗi điều kiện và điều kiện thứ nhất ở bên phải. Bên trái là bảng khi vừa xếp. Bên phải là bảng sau bước thứ nhất, bước khử số trên cùng của hai cột kia. Hình vẽ sơ đồ, không theo tỉ lệ; theo bảng cột trong bản dịch của Mikami [@mikami1913, p. 18].
:::

## Mục tiêu

Sau chương này bạn có thể:

1. giải một hệ tuyến tính trên các cột của một bảng que tính, và chứng minh rằng quy tắc fangcheng là phép khử;
2. chứng minh bất đẳng thức của Liu Hui cho các đa giác nội tiếp, và nói vì sao 355/113 và các cận của Zu Chongzhi là hai kết quả;
3. giải $ax - by = c$ bằng kuttaka, và giải bài toán của Sunzi bằng định lý phần dư Trung Hoa;
4. hợp các nghiệm của $x^2 - Ny^2 = k$, và dùng các bổ đề của Brahmagupta và phương pháp vòng để đi tới $k = 1$;
5. chặn phần dư của chuỗi cho $\pi/4$, và đo tác dụng của các số hạng hiệu chỉnh cuối của Madhava (Madhava's end correction);
6. nói mỗi niên đại của chương dựa trên bằng chứng nào, từ các tờ Bakhshali tới các chuỗi Kerala.

## Kiến thức cần có

Từ A1 bạn cần [[gaussian-elimination|phép khử]] trên các hàng của một hệ (@thm:row-operations-preserve). Từ F1 bạn cần [[extended-euclidean-algorithm|thuật toán Euclid mở rộng]] (@alg:extended-euclid), điều kiện cho phương trình $ax + by = c$ (@prop:div-linear-solvable) và [[chinese-remainder-theorem|định lý phần dư Trung Hoa]] (@thm:chinese-remainder). Từ N1 bạn cần [[alternating-series|chuỗi đan dấu]] cho $\pi/4$ (@ex:ps-log2-leibniz). Từ Chương 1 bạn cần [[inverse-variance-weighted-mean|trung bình có trọng số]] của các tuổi cacbon phóng xạ (@ex:srcm-bakhshali-five), và từ Chương 4 bạn cần phép nhân đôi các đa giác (@prop:arch-doubling).
