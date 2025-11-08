if __name__=="__main__":
    root = tk.Tk()

    model = TaskModel()
    view = TaskView()
    controller = TaskController(model, view)

    app = TaskApp(root, controller)

    root.mainloop()