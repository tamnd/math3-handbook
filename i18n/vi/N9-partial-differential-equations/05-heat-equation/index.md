---
title: "Phương trình truyền nhiệt và nhân nhiệt"
source: content/N9-partial-differential-equations/05-heat-equation/index.md
source_hash: "6a20ae2f"
translator: agent
reviewed_by: ""
---

Một giọt mực nhỏ rơi vào một ống dài và mảnh chứa nước đứng yên, và mực lan ra hai phía. Sau một thời gian $t$, mực đã đi xa đến đâu? Nếu mực cần một giờ cho xentimét đầu tiên thì nó cần bao lâu cho xentimét thứ hai? @fig:pht-opening cho thấy câu trả lời của chương này: bề rộng của đám mực tăng như $\sqrt t$. Vậy để đi xa gấp đôi, mực cần thời gian gấp bốn.

::: figure fig:pht-opening {fig=n9-pht-opening width=0.8}
Nhân nhiệt $K_t(x) = (4\pi t)^{-1/2} e^{-x^2/(4t)}$ trong một chiều không gian tại các thời điểm $t = \frac{1}{16}, \frac14, 1, 4$. Diện tích dưới mỗi đường cong bằng $1$. Từ một đường cong sang đường cong kế tiếp, thời gian tăng lên $4$ lần, bề rộng tăng gấp đôi, còn độ cao giảm một nửa.
:::

Mật độ của mực và nhiệt độ của một vật tuân theo cùng một phương trình, đó là phương trình truyền nhiệt. Một nghiệm của nó, nhân nhiệt, mô tả giọt mực, và tổng của các giọt mô tả mọi giá trị ban đầu khác. Sau đó ta hỏi liệu còn nghiệm nào khác không. Trên một tập bị chặn, một nguyên lý cực đại trả lời là không. Trên toàn không gian, câu trả lời phụ thuộc vào việc nghiệm được phép tăng nhanh đến đâu. Trong một ví dụ của Tychonoff, một thanh nóng lên mà không có nguyên nhân nào.

## Mục tiêu

Sau chương này bạn có thể:

- tìm nhân nhiệt từ phép co giãn của phương trình;
- giải phương trình truyền nhiệt trên $\mathbb{R}^n$ với dữ kiện bị chặn và với dữ kiện tăng như $e^{a|x|^2}$;
- giải phương trình đó khi có nguồn, và trên một nửa đường thẳng bằng phép phản xạ;
- chứng minh nguyên lý cực đại trên một tập bị chặn, và dùng nó để so sánh các nghiệm;
- chỉ ra nghiệm trên $\mathbb{R}^n$ là duy nhất trong lớp nào, và đưa ra một ví dụ ở ngoài lớp này;
- chứng minh rằng các nghiệm là trơn, và giải thích vì sao thời gian không thể chạy ngược;
- tính nghiệm bằng một lược đồ hiện và một lược đồ ẩn, và chặn sai số của chúng.

## Kiến thức cần có

Từ Chương 1 bạn cần phương trình truyền nhiệt như một định luật cân bằng và ý nghĩa của một bài toán đặt chỉnh (@eq:pcl-heat, @def:pcl-well-posed). Từ Chương 3 bạn cần toán tử Laplace của một hàm xuyên tâm (@eq:plp-radial-laplacian). Từ N6 bạn cần định lý hội tụ bị trội, tích phân phụ thuộc tham số, định lý Fubini và tích phân Gauss (@thm:mct-dominated, @thm:mct-parameter-derivative, @thm:fub-fubini, @prop:cvar-gaussian). Từ N5 bạn cần các ước lượng Cauchy (@thm:cif-estimates), và từ N8 bạn cần biến đổi Fourier của một hàm Gauss (@thm:ftr-gaussian).

Trong chương này, $x$ là một điểm của $\mathbb{R}^n$ với $n \ge 1$, $t$ là thời gian, và $\Delta$ là toán tử Laplace chỉ theo $x$. Ta chọn đơn vị sao cho hệ số khuếch tán bằng $1$. Với hệ số khuếch tán $k > 0$, hãy thay $t$ bằng $kt$ trong mọi công thức: nếu $u(x, t)$ giải $u_t = \Delta u$ thì $v(x, t) = u(x, kt)$ giải $v_t = k \Delta v$. Các hàm đều là hàm thực, trừ khi văn bản nói khác.
