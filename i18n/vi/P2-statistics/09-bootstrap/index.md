---
title: "Bootstrap"
source: content/P2-statistics/09-bootstrap/index.md
source_hash: "693bc06e"
translator: agent
reviewed_by: ""
---

Dữ liệu giấc ngủ của Student là mười hiệu số giờ ngủ: 1.2, 2.4, 1.3, 1.3, 0.0, 1.0, 1.8, 0.8, 4.6 và 1.4 (@ex:desc-sleep-data). Trung bình của chúng là 1.58 và trung vị là 1.3. Với trung bình, Chương 2 cho sai số chuẩn $s/\sqrt{n} = 0.389$. Với trung vị thì không có công thức như vậy. Công thức mẫu lớn của @prop:sdist-quantile-asymptotic cần mật độ của phân phối tại trung vị của nó, và mười con số không cho ta biết mật độ đó.

Bootstrap trả lời bằng một phép tính. Rút mười giá trị từ dữ liệu có hoàn lại, sao cho có giá trị xuất hiện hai lần và có giá trị không xuất hiện lần nào, rồi tính thống kê. Làm lại nhiều lần. Độ phân tán của các kết quả ước lượng độ phân tán của thống kê. @fig:boot-opening cho thấy ba mẫu lấy lại như vậy và các trung bình của 2000 mẫu. Độ lệch chuẩn của chúng là 0.371, gần với công thức. Cũng phép tính ấy, với trung vị thay cho trung bình, cho sai số chuẩn khoảng 0.23 cho trung vị.

::: figure fig:boot-opening {fig=p2-boot-opening width=0.82}
(a) Dữ liệu giấc ngủ (hàng trên cùng) và ba mẫu bootstrap, mỗi mẫu gồm mười lần rút có hoàn lại từ dữ liệu. Một giá trị được rút từ hai lần trở lên là một chồng chấm. (b) Biểu đồ tần số ghép nhóm của các trung bình của 2000 mẫu bootstrap, cùng trung bình dữ liệu 1.58. Biểu đồ có đuôi phải dài hơn, do giá trị 4.6 gây ra.
:::

Ý tưởng là coi dữ liệu như tổng thể. Dữ liệu xác định phân phối thực nghiệm $F_n$, phân phối đặt khối lượng $\frac1n$ tại mỗi giá trị. Ta không thể rút mẫu mới từ phân phối chưa biết $F$, nhưng có thể rút bao nhiêu mẫu tùy ý từ $F_n$. Nếu $F_n$ gần $F$, thì hành vi của một thống kê dưới $F_n$ hẳn phải gần hành vi của nó dưới $F$. Định lý Glivenko-Cantelli ở Chương 1 nói rằng $F_n$ gần $F$ khi $n$ lớn.

Chương này bắt đầu với nguyên lý thế vào: nhiều tham số là hàm $T(F)$ của phân phối, và $T(F_n)$ ước lượng chúng. Bootstrap áp dụng cùng nguyên lý đó cho phân phối mẫu của một thống kê. Ta tính sai số chuẩn, độ chệch và bốn loại khoảng tin cậy từ các mẫu lấy lại, và chứng minh rằng bootstrap cho câu trả lời đúng với trung bình và sai với giá trị lớn nhất. Sau đó là bootstrap tham số, phương pháp jackknife lâu đời hơn, và các kiểm định bằng lấy mẫu lại.

## Mục tiêu

Sau chương này, bạn có thể:

- viết một tham số dưới dạng phiếm hàm $T(F)$ và tìm ước lượng thế vào của nó;
- mô tả phân phối bootstrap của một thống kê, tính nó chính xác với mẫu nhỏ và bằng Monte Carlo với mẫu lớn, và tách sai số thống kê khỏi sai số Monte Carlo;
- tính sai số chuẩn, độ chệch và khoảng tin cậy bootstrap, và chọn số lần lấy mẫu lại;
- chứng minh rằng bootstrap của trung bình là vững, còn bootstrap của giá trị lớn nhất thì không;
- dùng bootstrap tham số, phương pháp jackknife và các kiểm định bootstrap;
- viết các phương pháp này bằng Go với một bộ sinh có hạt giống.

## Kiến thức cần có

Từ P1, bạn cần công thức phương sai toàn phần (@thm:total-variance), luật mạnh số lớn (@thm:strong-law) và định lý giới hạn trung tâm cùng cận Berry-Esseen (@thm:clt, @prop:berry-esseen, @prop:clt-polya). Bạn cũng cần giới hạn $(1 + c_n/n)^n \to e^c$ (@lem:clt-exp-limit), khoảng tin cậy (@def:confidence-interval) và phương pháp Monte Carlo (@def:monte-carlo-estimator, @thm:monte-carlo-error). Từ Chương 1, bạn cần hàm phân phối thực nghiệm, các thống kê thứ tự, các phân vị mẫu và định lý Glivenko-Cantelli (@def:desc-ecdf, @def:desc-order-statistics, @def:desc-sample-quantile, @thm:desc-glivenko-cantelli). Từ Chương 2, bạn cần phân phối mẫu, phương pháp delta và định lý Slutsky (@def:sdist-sampling-distribution, @prop:sdist-delta-method, @thm:sdist-slutsky). Từ Chương 3 và 4, bạn cần độ chệch, sai số bình phương trung bình và ước lượng hợp lý cực đại (@def:pest-bias, @def:pest-mse, @def:mle-mle).
