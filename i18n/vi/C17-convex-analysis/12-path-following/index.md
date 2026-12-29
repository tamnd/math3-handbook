---
title: "Phương pháp điểm trong bám đường"
source: content/C17-convex-analysis/12-path-following/index.md
source_hash: "4f7e579f"
translator: agent
reviewed_by: ""
---

Phương pháp đơn hình đi trên các cạnh của một đa diện. Một phương pháp điểm trong đi xuyên qua phần trong. Nó bám theo một đường cong, đường trung tâm, từ tâm của tập chấp nhận được đến một nghiệm, và mỗi bước của phương pháp Newton đưa nó đi tiếp dọc theo đường cong. Mỗi điểm trên đường trung tâm có kèm một chứng chỉ: giá trị tại điểm đó cách giá trị tối ưu không quá $\nu/t$, trong đó $\nu$ là tham số của hàm chắn và $t$ là vị trí trên đường. Năm 1988 Renegar đưa ra phương pháp bám đường đầu tiên có cận đa thức, và Nesterov và Nemirovski mở rộng nó cho mọi tập lồi có một hàm chắn tốt.

::: figure fig:pfol-path {fig=c17-pfol-path width=0.75}
Bài toán quy hoạch của cuốn sách ở @sec:pfol-opening. Các đường mảnh là các đường mức của $3 x_1 + 2 x_2$. Đường cong đậm là đường trung tâm $x(t)$, từ tâm giải tích tại $t = 0$ đến nghiệm $(3, 1)$. Các điểm được đánh dấu là $x(t)$ với $t = 0.3$, $1$ và $3$.
:::

Chương này chứng minh rằng $O(\sqrt{\nu} \log(\nu/\varepsilon))$ bước Newton giảm khe theo hệ số $\varepsilon$. Sau đó chương bám theo bài toán gốc và bài toán đối ngẫu cùng một lúc, và chứng minh rằng đường của một quy hoạch tuyến tính hoặc một quy hoạch nửa xác định kết thúc tại một nghiệm có hạng lớn nhất. Với ba nón chính, có một ma trận co giãn đối xử với điểm gốc và điểm đối ngẫu như nhau, và điều này cho phương pháp Nesterov-Todd. Với các quy hoạch tuyến tính có dữ liệu hữu tỉ, phương pháp cho một nghiệm chính xác trong thời gian đa thức. Chương kết thúc với hai định lý, chỉ phát biểu, không chứng minh. Chúng cho thấy rằng, theo một nghĩa chính xác, không phương pháp điểm trong nào dựa trên một hàm chắn tự tương hợp là đa thức mạnh.

Các chương trình nằm trong `examples/C17/pathfollowing/`.

## Mục tiêu

Sau chương này bạn có thể:

- định nghĩa đường trung tâm của một hàm chắn tự tương hợp, và chặn khe trên đường và gần đường;
- chứng minh rằng các bước ngắn giữ cho độ giảm Newton nhỏ, và đếm số bước;
- khởi động phương pháp từ một điểm trong bất kỳ, và nêu chi phí của một bước Newton với các hàm chắn chính;
- viết đường trung tâm gốc-đối ngẫu của một quy hoạch nón, và chứng minh các tính chất của giới hạn của nó với quy hoạch tuyến tính và quy hoạch nửa xác định;
- tính điểm co giãn của hai ma trận xác định dương, và phân tích các bước ngắn theo hướng Nesterov-Todd;
- làm tròn một điểm của đường thành một nghiệm chính xác của một quy hoạch tuyến tính, và so sánh số bước với phương pháp ellipsoid;
- phát biểu các định lý cho thấy rằng các phương pháp điểm trong dựa trên hàm chắn tự tương hợp không phải là đa thức mạnh.

## Kiến thức cần có

Từ Chương 7: độ dài bit và các đỉnh của một đa diện (@def:lpcx-bit-size, @lem:lpcx-vertex-bits), định lý Goldman và Tucker (@thm:lpcx-goldman-tucker) và phương pháp ellipsoid (@thm:lpcx-khachiyan). Từ Chương 8 và 9: quy hoạch nón và đối ngẫu của nó (@def:cprg-conic-program, @thm:cdfr-conic-duality). Từ Chương 11: hàm chắn tự tương hợp và tham số của nó, bước Newton, ellipsoid Dikin, tâm giải tích và các hàm chắn thuần nhất của nón (@def:scbr-barrier, @thm:scbr-newton, @thm:scbr-dikin, @thm:scbr-centre, @prop:scbr-homogeneous). Từ C4: hàm tự tương hợp (@def:ipm-self-concordant), độ giảm Newton (@def:qnwt-decrement) và các đoạn thẳng đi vào phần trong (@lem:cvxs-segment). Từ A2: căn bậc hai của ma trận xác định dương (@thm:spec-square-root).
